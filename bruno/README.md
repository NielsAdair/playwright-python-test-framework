# Bruno API collection

The same API checks as the pytest suite, as a [Bruno](https://www.usebruno.com) collection:
plain-text `.bru` files you can open in the Bruno app or run from the command line.

| Folder | Requests |
| --- | --- |
| Restful-Booker | Auth token, then create, read, update, delete a booking; bad token (403); deleted booking (404); known defect: 500 for missing fields |
| FHIR Patient | Capability statement (R4); create, read, search, update, delete a patient; deleted = 410 Gone; unknown = 404 with OperationOutcome; invalid gender rejected |

Requests in each folder run in order and pass values along with `bru.setVar()`
(the auth token, the new booking id, the new patient id).

## Run it in the Bruno app

1. Open Bruno → **Open Collection** → choose this `bruno` folder.
2. Pick the **Public** environment (top right).
3. Right-click a folder → **Run** to run its requests in order and see the test results.

## Run it from the command line

```bash
npm install -g @usebruno/cli
cd bruno
bru run --env Public
```

Add `--reporter-html results.html` for an HTML report.

The test data is made up. The FHIR server is HAPI's public test server, which is purged regularly.
