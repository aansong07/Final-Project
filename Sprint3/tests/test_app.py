import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest


SPRINT3_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SPRINT3_DIR))

import app as app_module
from schemas import RecipeDraft


@pytest.fixture
def client(tmp_path, monkeypatch):
    app_module.DATABASE_PATH = tmp_path / "recipes.db"
    app_module.initialize_database()
    app_module.app.config.update(TESTING=True)
    with app_module.app.test_client() as test_client:
        yield test_client


@patch("app.OpenAI")
def test_ai_process_requires_api_key(mock_openai, client, monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    response = client.post("/api/ai/process", json={"text": "Make lentil soup"})

    assert response.status_code == 503
    assert response.get_json() == {"error": "AI drafting is not configured."}
    mock_openai.assert_not_called()


@patch("app.OpenAI")
def test_ai_process_returns_mocked_draft_without_saving(mock_openai, client, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    draft = RecipeDraft(
        name="Vegan Lentil Soup",
        prepMinutes=25,
        tags=["protein", "fiber", "vegan"],
        ingredients=["lentils", "carrots"],
        steps=["Simmer lentils and carrots."],
    )
    mock_openai.return_value.beta.chat.completions.parse.return_value = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(refusal=None, parsed=draft)
            )
        ]
    )

    count_before = len(client.get("/api/recipes").get_json())
    response = client.post(
        "/api/ai/process",
        json={"text": "A quick vegan lentil soup"},
    )

    assert response.status_code == 200
    payload = response.get_json()
    assert payload["name"] == "Vegan Lentil Soup"
    assert payload["tags"] == ["protein", "fiber", "vegan", "vegetarian"]
    assert len(client.get("/api/recipes").get_json()) == count_before
    mock_openai.return_value.beta.chat.completions.parse.assert_called_once()


@patch("app.OpenAI")
def test_ai_process_handles_malformed_mocked_output(mock_openai, client, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    mock_openai.return_value.beta.chat.completions.parse.return_value = SimpleNamespace(
        choices=[
            SimpleNamespace(
                message=SimpleNamespace(refusal=None, parsed=None)
            )
        ]
    )

    response = client.post("/api/ai/process", json={"text": "Describe a recipe"})

    assert response.status_code == 502
    assert response.get_json() == {
        "error": "The AI service returned an invalid recipe draft."
    }
