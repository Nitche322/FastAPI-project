import os
import sys
from pathlib import Path
from logging.config import fileConfig

from alembic import context
from sqlalchemy import create_engine

# ─────────────────────────────
# FIX ENCODING (ВАЖНО ДЛЯ WINDOWS + psycopg2)
# ─────────────────────────────
os.environ.setdefault("PGCLIENTENCODING", "UTF8")
os.environ.setdefault("PYTHONUTF8", "1")
os.environ.setdefault("LC_ALL", "C")
os.environ.setdefault("LANG", "C")

# ─────────────────────────────
# PATH FIX
# ─────────────────────────────
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from delivery_service.database import Base
import delivery_service.models  # noqa: F401

# ─────────────────────────────
# ALEMBIC CONFIG
# ─────────────────────────────
config = context.config

if config.config_file_name is not None:
    fileConfig(config.config_file_name)

target_metadata = Base.metadata


# ─────────────────────────────
# OFFLINE MODE
# ─────────────────────────────
def run_migrations_offline():
    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


# ─────────────────────────────
# ONLINE MODE (FIXED)
# ─────────────────────────────
def run_migrations_online():
    import os

    raw_url = config.get_main_option("sqlalchemy.url")

    # 💣 FIX Windows encoding crash psycopg2/libpq
    os.environ["PGCLIENTENCODING"] = "UTF8"
    os.environ["PGCLIENTENCODING"] = "utf8"

    connectable = create_engine(
        raw_url,
        pool_pre_ping=True,
        connect_args={
            "client_encoding": "utf8",
            "options": "-c client_encoding=utf8"
        },
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
        )

        with context.begin_transaction():
            context.run_migrations()


# ─────────────────────────────
# ENTRYPOINT
# ─────────────────────────────
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()