from app import app


def test_home_returns_running_message():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Water Leakage Complaint System is Running!" in response.data
