# qa-testbed

Tiny FastAPI demo used by the autonomous engineering pipeline as a QA test bed.

## Run

    docker compose up --build

Then visit http://localhost:3000

## Test

    pip install -r requirements.txt
    pytest -v
