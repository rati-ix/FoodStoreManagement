
import os
import subprocess
from datetime import datetime

from database.db import DB_CONFIG


def create_backup():
    os.makedirs("backups", exist_ok=True)

    backup_name = datetime.now().strftime(
        "food_store_%Y-%m-%d_%H-%M-%S.backup"
    )

    backup_path = os.path.abspath(
        os.path.join("backups", backup_name)
    )

    env = os.environ.copy()
    env["PGPASSWORD"] = DB_CONFIG["password"]

    subprocess.run([
        r"C:\Program Files\PostgreSQL\18\bin\pg_dump.exe",
        "-h", DB_CONFIG["host"],
        "-p", str(DB_CONFIG["port"]),
        "-U", DB_CONFIG["user"],
        "-d", DB_CONFIG["database"],
        "-F", "c",
        "-f", backup_path
    ], env=env, check=True)

    return backup_path
