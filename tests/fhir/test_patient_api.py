"""FHIR R4 Patient API tests: the kind of checks used when testing
healthcare system integrations (EHRs, lab systems, patient portals)."""
import time

import pytest

from tests.fhir.conftest import IDENTIFIER_SYSTEM, make_patient

pytestmark = pytest.mark.fhir


def test_server_supports_fhir_r4(fhir):
    """The CapabilityStatement says what the server supports."""
    response = fhir.get("metadata")

    assert response.status == 200
    body = response.json()
    assert body["resourceType"] == "CapabilityStatement"
    assert body["fhirVersion"].startswith("4.0")


@pytest.mark.smoke
def test_create_patient_returns_201_with_new_id(fhir, identifier_value):
    response = fhir.post("Patient", data=make_patient(identifier_value))

    assert response.status == 201
    body = response.json()
    assert body["resourceType"] == "Patient"
    assert body["id"], "server should assign an id"
    assert body["meta"]["versionId"] == "1"

    fhir.delete(f"Patient/{body['id']}")  # clean up


def test_read_patient_returns_saved_data(fhir, new_patient, identifier_value):
    response = fhir.get(f"Patient/{new_patient['id']}")

    assert response.status == 200
    patient = response.json()
    assert patient["name"][0]["family"] == "Testpatient"
    assert patient["name"][0]["given"] == ["Playwright"]
    assert patient["gender"] == "female"
    assert patient["birthDate"] == "1985-04-12"
    assert {"system": IDENTIFIER_SYSTEM, "value": identifier_value} in patient["identifier"]


def test_search_by_identifier_finds_exactly_one_patient(fhir, new_patient, identifier_value):
    """Search returns a Bundle. Our unique identifier should match one patient."""
    entries = []
    for _ in range(5):  # give the server's search index a moment to catch up
        response = fhir.get("Patient", params={"identifier": f"{IDENTIFIER_SYSTEM}|{identifier_value}"})
        assert response.status == 200
        bundle = response.json()
        assert bundle["resourceType"] == "Bundle"
        assert bundle["type"] == "searchset"
        entries = bundle.get("entry", [])
        if entries:
            break
        time.sleep(1)

    assert len(entries) == 1
    assert entries[0]["resource"]["id"] == new_patient["id"]


def test_update_patient_saves_change_and_increments_version(fhir, new_patient, identifier_value):
    updated = make_patient(
        identifier_value,
        id=new_patient["id"],
        telecom=[{"system": "phone", "value": "555-0199", "use": "mobile"}],
    )
    response = fhir.put(f"Patient/{new_patient['id']}", data=updated)

    assert response.status == 200
    assert response.json()["meta"]["versionId"] == "2"

    # Read it back to confirm the change was really saved
    saved = fhir.get(f"Patient/{new_patient['id']}").json()
    assert saved["telecom"][0]["value"] == "555-0199"


def test_deleted_patient_returns_410_gone(fhir, new_patient):
    """FHIR distinguishes 'deleted' (410 Gone) from 'never existed' (404)."""
    delete = fhir.delete(f"Patient/{new_patient['id']}")
    assert delete.status in (200, 204)

    assert fhir.get(f"Patient/{new_patient['id']}").status == 410


def test_unknown_patient_returns_404_with_operation_outcome(fhir):
    response = fhir.get("Patient/does-not-exist-pw-portfolio-0000")

    assert response.status == 404
    assert response.json()["resourceType"] == "OperationOutcome"


def test_invalid_gender_code_is_rejected(fhir, identifier_value):
    """gender must be one of male | female | other | unknown."""
    response = fhir.post("Patient", data=make_patient(identifier_value, gender="banana"))

    assert response.status in (400, 422)
    assert response.json()["resourceType"] == "OperationOutcome"
