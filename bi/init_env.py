"""Generate local-only credentials; never overwrite an existing environment."""
import os
import secrets
from pathlib import Path


def main():
    path = Path(__file__).with_name(".env")
    values = {
        "DB_PASSWORD": secrets.token_urlsafe(32),
        "BI_READER_PASSWORD": secrets.token_urlsafe(32),
        "MB_ADMIN_EMAIL": "admin@adventureworks.local",
        "MB_ADMIN_PASSWORD": "Aw1!" + secrets.token_urlsafe(28),
        "METABASE_PORT": "3000",
    }
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        print("Existing bi/.env preserved.")
        return
    with os.fdopen(fd, "w") as stream:
        stream.write("".join(f"{key}={value}\n" for key, value in values.items()))
    print("Created bi/.env with mode 0600. Credentials were not printed.")


if __name__ == "__main__":
    main()
