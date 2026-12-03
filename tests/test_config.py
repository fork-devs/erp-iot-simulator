from app.core.config import Settings


def test_default_config():
    settings = Settings()
    assert settings.SERVER_PORT == 8089
    assert settings.ENVIRONMENT == "dev"
    assert settings.INGESTION_URL == "http://localhost:8087/api/v1/iot/telemetry"
    assert settings.BATCH_INGESTION_URL == "http://localhost:8087/api/v1/telemetry-batches"
    assert settings.EMISSION_MODE == "STREAM"
    assert settings.DEFAULT_BRANCH_ID == "00000000-0000-0000-0000-000000000002"
    assert settings.DEFAULT_RANDOM_SEED == 42
    assert settings.DEFAULT_RATE_LIMIT == 50


def test_custom_env_config(monkeypatch):
    monkeypatch.setenv("SERVER_PORT", "9999")
    monkeypatch.setenv("DEFAULT_RATE_LIMIT", "500")
    monkeypatch.setenv("DEFAULT_RANDOM_SEED", "12345")
    monkeypatch.setenv("EMISSION_MODE", "BATCH")
    monkeypatch.setenv("DEFAULT_BRANCH_ID", "branch-custom-99")
    monkeypatch.setenv("INGESTION_URL", "https://ingestion.example.test/api/v1/iot/telemetry")
    monkeypatch.setenv("BATCH_INGESTION_URL", "https://ingestion.example.test/api/v1/telemetry-batches")

    settings = Settings()
    assert settings.SERVER_PORT == 9999
    assert settings.DEFAULT_RATE_LIMIT == 500
    assert settings.DEFAULT_RANDOM_SEED == 12345
    assert settings.EMISSION_MODE == "BATCH"
    assert settings.DEFAULT_BRANCH_ID == "branch-custom-99"
    assert settings.INGESTION_URL == "https://ingestion.example.test/api/v1/iot/telemetry"
    assert settings.BATCH_INGESTION_URL == "https://ingestion.example.test/api/v1/telemetry-batches"
