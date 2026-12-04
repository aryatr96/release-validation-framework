
from app import app


def test_platform_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_platform_version():
    client = app.test_client()

    response = client.get("/version")

    assert response.status_code == 200
    assert response.json["version"] == "1.1.0"


def test_release_is_ready():
    client = app.test_client()

    response = client.get("/release")

    assert response.status_code == 200
    assert response.json["release_status"] == "ready"


def test_release_version_is_correct():
    client = app.test_client()

    response = client.get("/release")

    assert response.json["version"] == "1.1.0"


def test_invalid_endpoint():
    client = app.test_client()

    response = client.get("/invalid")

    assert response.status_code == 404
