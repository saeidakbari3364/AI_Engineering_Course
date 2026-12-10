from app.core.config import get_app_mode


def test_read_app_mode_env(monkeypatch):
    monkeypatch.setenv('APP_MODE', 'test')

    assert get_app_mode() == 'test'


def test_fallback_app_mode_env(monkeypatch):
    monkeypatch.delenv('APP_MODE', raising=False)

    assert get_app_mode() == "development"