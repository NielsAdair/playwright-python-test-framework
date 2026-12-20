"""Fixtures for FHIR API tests against the public HAPI FHIR R4 test server.

HAPI's public server is for testing only and is purged regularly.
Every patient here is made up and tagged with a unique identifier so tests
never touch anyone else's data.
"""
import uuid

import pytest

# Trailing slash matters: relative paths like "Patient" resolve under /baseR4/
FHIR_BASE_URL = "https://hapi.fhir.org/baseR4/"
FHIR_JSON = "application/fhir+json"
IDENTIFIER_SYSTEM = "urn:example:playwright-portfolio"


def make_patient(identifier_value: str, **overrides) -> dict:
    """A made-up Patient resource with a unique identifier."""
    patient = {
        "resourceType": "Patient",
        "identifier": [{"system": IDENTIFIER_SYSTEM, "value": identifier_value}],
        "active": True,
        "name": [{"use": "official", "family": "Testpatient", "given": ["Playwright"]}],
        "gender": "female",
        "birthDate": "1985-04-12",
        "telecom": [{"system": "phone", "value": "555-0100", "use": "home"}],
    }
    patient.update(overrides)
    return patient


@pytest.fixture(scope="session")
def fhir(playwright):
    context = playwright.request.new_context(
        base_url=FHIR_BASE_URL,
        extra_http_headers={"Accept": FHIR_JSON, "Content-Type": FHIR_JSON},
        timeout=30_000,  # the public server can be slow
    )
    yield context
    context.dispose()


@pytest.fixture
def identifier_value() -> str:
    return f"pw-{uuid.uuid4()}"


@pytest.fixture
def new_patient(fhir, identifier_value):
    """Create a patient for one test, then delete it afterward."""
    response = fhir.post("Patient", data=make_patient(identifier_value))
    assert response.status == 201, f"Could not create test patient: {response.status} {response.text()}"
    created = response.json()
    yield created
    fhir.delete(f"Patient/{created['id']}")
