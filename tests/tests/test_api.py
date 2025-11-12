from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_reverse_endpoint():
    r = client.get("/reverse", params={"text": "moshe"})
    assert r.status_code == 200
    data = r.json()
    assert data == {"original": "moshe", "reversed_text": "ehsom"}

def test_uppercase_endpoint():
    r = client.get("/uppercase/HelloWorld")
    assert r.status_code == 200
    data = r.json()
    assert data == {"original": "HelloWorld", "uppercased": "HELLOWORLD"}

def test_remove_vowels_endpoint():
    r = client.post("/remove-vowels", json={"text": "Hello"})
    assert r.status_code == 200
    data = r.json()
    assert data == {"original": "Hello", "without_vowels": "Hll"}

def test_remove_every_third_endpoint():
    r = client.post("/remove-every-third", json={"text": "abcdefghi"})
    assert r.status_code == 200
    data = r.json()
    assert data == {"original": "abcdefghi", "result": "abdegh"}

def test_letter_counts_endpoint(tmp_path):
    r = client.post("/letter-counts", json={"text": "Mississippi"})
    assert r.status_code == 200
    data = r.json()
    assert "original" in data
    assert "counts" in data
    assert data["counts"] == {"m":1, "i":4, "s":4, "p":2}
    assert data["saved_to"].endswith("data/letter_counts.json")
