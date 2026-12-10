
from unittest.mock import patch

from fastapi.testclient import TestClient

from stibe import (
    app,
    health_check,
    main,
    read_root,
    service_info,
)

client = TestClient(app)


def test_read_root():
    result = read_root()

    assert result["message"] == "Welcome to STIBE REST API"
    assert result["status"] == "running"


def test_health_check():
    result = health_check()

    assert result == {"status": "ok"}


def test_service_info():
    result = service_info()

    assert result["service"] == "STIBE REST API"
    assert result["version"] == app.version


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_info_endpoint():
    response = client.get("/info")

    assert response.status_code == 200
    assert response.json()["service"] == "STIBE REST API"
    assert response.json()["version"] == app.version


def test_main():
    with patch("stibe.uvicorn.run") as mock_run:
        main()

        mock_run.assert_called_once_with(
            app, host="127.0.0.1", port=8000
        )
