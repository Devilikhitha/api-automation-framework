![API Tests](https://github.com/Devilikhitha/api-automation-framework/actions/workflows/api-tests.yaml/badge.svg)
# API Automation Framework

API test automation framework built with Python, PyTest and requests,
tested against the public restful-booker API.

## Tech Stack
- Python 3
- PyTest (fixtures, parametrization, markers)
- requests
- jsonschema (response structure validation)
- Postman and Newman (manual and CLI API testing)

## Project Structure
```
api-test/
    clients/
        booker_client.py        # API client class (one method per endpoint)
    tests/
        conftest.py             # shared fixtures
        booker/
            conftest.py         # token, client, test data, cleanup fixtures
            test_booking_crud.py
            test_booking_negative.py
        test_posts.py
        test_auth.py
        test_params.py
        test_schema.py
    pytest.ini
    requirements.txt
```

## Features
- Full CRUD coverage (create, read, update with PUT/PATCH, delete)
- Token-based authentication using a session-scoped fixture
- Test data created and cleaned up automatically using yield fixtures
- Negative tests: missing token, invalid token, non-existent booking, missing fields
- Parametrized tests for multiple data sets
- JSON schema validation of responses

## How to Run
```
git clone https://github.com/<your-username>/api-automation-framework.git
cd api-automation-framework
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pytest tests/booker -v
```

## API Behaviour Observed (restful-booker)
- Create booking returns 200 (not 201)
- Delete returns 201 (not 204)
- Login returns 200 even for wrong credentials; the error is in the body
- Missing token returns 403 (not 401)
- Missing required field returns 500 (should be 400)

## Notes
- Tests run against a shared public server, so first calls can be slow.
- Credentials used are the public demo credentials of restful-booker.

## Author
Ch Devi Likhitha, QA Automation Engineer
