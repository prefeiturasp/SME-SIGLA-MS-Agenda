import os

from dotenv import load_dotenv

load_dotenv()
os.environ.setdefault("SECRET_KEY", "test-secret-key")
os.environ.setdefault("DB_PASSWORD", "postgres")

from .settings import *

# Middlewares do sigla_sdk podem não estar disponíveis no ambiente de testes.
MIDDLEWARE = [mw for mw in MIDDLEWARE if not mw.startswith("sigla_sdk.")]

ELASTIC_APM = {**ELASTIC_APM, "ENABLED": False}

# PostgreSQL somente para testes (banco isolado)
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("TEST_DB_NAME", "agenda_test"),
        "USER": os.environ.get(
            "TEST_DB_USER", os.environ.get("DB_USER", "postgres")
        ),
        "PASSWORD": os.environ.get(
            "TEST_DB_PASSWORD", os.environ.get("DB_PASSWORD", "postgres")
        ),
        "HOST": os.environ.get(
            "TEST_DB_HOST", os.environ.get("DB_HOST", "localhost")
        ),
        "PORT": os.environ.get(
            "TEST_DB_PORT", os.environ.get("DB_PORT", "5432")
        ),
    }
}
