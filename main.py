"""Fake Prefect flow that reads values from Prefect Secret blocks."""

from prefect import flow, task
from prefect.blocks.system import Secret

# Block document names — create these in the UI or via setup_secrets.py
API_KEY_BLOCK = "test"


@task(name="fake-fetch-data")
def fake_fetch_data() -> str:
    """Pretend to call an API and database using loaded secrets."""
    return "TEST"

@flow(name="fake-secrets-flow", log_prints=True)
def fake_secrets_flow() -> None:
    """Load secrets from Prefect blocks and run a fake pipeline."""
    api_key_block = Secret.load(API_KEY_BLOCK)
    database_url_block = api_key_block.get()

    print(fake_fetch_data())
 

if __name__ == "__main__":
    fake_secrets_flow()
