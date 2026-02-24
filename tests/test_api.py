# tests/test_api.py

def test_create_and_list(client):
    ev = {"type": "login", "user": "bob"}
    r = client.post("/events", json=ev)
    assert r.status_code == 201

    r = client.get("/events")
    assert r.status_code == 200
    assert r.json()[0]["type"] == "login"

def test_filtering_and_stats(client):
    client.post("/events", json={"type": "purchase", "user": "alice"})
    r = client.get("/events?type=purchase")
    assert len(r.json()) == 1
    s = client.get("/stats").json()
    assert s["login"] >= 1 and s["purchase"] == 1
