from backend.api.main import health


def test_health_endpoint() -> None:
    assert health() == {"status": "ok"}

