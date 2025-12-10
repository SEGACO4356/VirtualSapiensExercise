import pytest
from fastapi.testclient import TestClient
from main import app

@pytest.fixture
def client():
  
    with TestClient(app) as test_client:
        yield test_client


def test_summary_returns_exactly_10_words_when_input_has_more(client):
  
    input_text = "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen"
    
    expected_first_10 = "one two three four five six seven eight nine ten"
    
    response = client.post(
        "/summaries",
        json={"text": input_text}  
    )
    

    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    
    data = response.json()
    
    assert data["summary"] == expected_first_10, \
        f"Expected '{expected_first_10}', got '{data['summary']}'"
    
    word_count = len(data["summary"].split())
    assert word_count == 10, f"Expected 10 words, got {word_count}"


def test_timestamp_field_is_present(client):

    input_text = "This is a test"
    
    response = client.post(
        "/summaries",
        json={"text": input_text}
    )
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert "timestamp" in data, "Response should contain 'timestamp' field"
    
    assert data["timestamp"], "Timestamp should not be empty"
    
    assert "T" in data["timestamp"], "Timestamp should be in ISO 8601 format"


def test_summary_returns_fewer_words_when_input_has_less(client):
    """
    Verifica que si el input tiene menos de 10 palabras,
    el summary contenga todas las palabras disponibles.
    """
    input_text = "one two three four five"
    
    response = client.post("/summaries", json={"text": input_text})
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["summary"] == input_text
    assert len(data["summary"].split()) == 5


def test_summary_with_empty_text(client):
    """
    Verifica el comportamiento con texto vacío.
    Debe devolver un summary vacío sin errores.
    """
    input_text = ""
    
    response = client.post("/summaries", json={"text": input_text})
    
    assert response.status_code == 200
    data = response.json()
    assert data["summary"] == ""
    assert data["word_count"] == 0


def test_word_count_matches_summary(client):

    input_text = "apple banana cherry date elderberry fig grape"
    
    response = client.post("/summaries", json={"text": input_text})
    
    assert response.status_code == 200
    data = response.json()
    
    assert data["word_count"] == 7
    assert data["word_count"] == len(data["summary"].split())


def test_word_count_is_10_for_long_text(client):

    input_text = "a b c d e f g h i j k l m n o p q r s t"
    
    response = client.post("/summaries", json={"text": input_text})
    
    assert response.status_code == 200
    data = response.json()
    assert data["word_count"] == 10


def test_invalid_request_body(client):

    response = client.post("/summaries", json={"wrong_field": "test"})
    
    assert response.status_code == 422


def test_handles_multiple_spaces(client):

    input_text = "one   two    three     four"
    
    response = client.post("/summaries", json={"text": input_text})
    
    assert response.status_code == 200
    data = response.json()
    assert data["summary"] == "one two three four"
    assert data["word_count"] == 4



# Para ejecutar los tests:
# $ pytest test_main.py -v
# 
# Para ejecutar con cobertura:
# $ pytest test_main.py -v --cov=main --cov-report=html
