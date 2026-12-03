# erp-iot-simulator

A project created with FastAPI CLI.

## Quick Start

### Start the development server

```bash
uv run fastapi dev
```

Visit http://localhost:8000

### Deploy to FastAPI Cloud

Sign up and log in at https://fastapicloud.com, then deploy with:

```bash
uv run fastapi deploy
```

## Project Structure

- `main.py` - Your FastAPI application
- `pyproject.toml` - Project dependencies

## Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [FastAPI Cloud](https://fastapicloud.com)

### Destinos de ingesta

El emisor usa URL completas: `INGESTION_URL` para `/api/v1/iot/telemetry` y `BATCH_INGESTION_URL` para `/api/v1/telemetry-batches`. Para preparar el manifiesto de Azure, configura `IOT_INGESTION_FQDN` con el nombre del servicio de ingesta de tu entorno y `IOT_DEVICE_KEY` con una clave autorizada, desde el mecanismo de secretos del despliegue. Para verificar carga de configuración y emisores, ejecuta `uv run --locked pytest -q`.
