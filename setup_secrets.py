"""Create demo Secret blocks in your Prefect workspace (run once)."""

from prefect.blocks.system import Secret

from main import API_KEY_BLOCK, DATABASE_URL_BLOCK


def setup_demo_secrets() -> None:
    Secret(value="sk-fake-demo-key-12345").save(API_KEY_BLOCK, overwrite=True)
    Secret(value="postgresql://user:pass@db.example.com:5432/app").save(
        DATABASE_URL_BLOCK,
        overwrite=True,
    )
    print(f"Saved blocks: {API_KEY_BLOCK!r}, {DATABASE_URL_BLOCK!r}")


if __name__ == "__main__":
    setup_demo_secrets()
