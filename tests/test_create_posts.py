def test_create_post(api_client):

    payload = {
        "userId": 1,
        "title": "Automation Testing",
        "body": "Testing API using Python and pytest"
    }

    response = api_client["session"].post(
        f'{api_client["base_url"]}/posts',
        json=payload,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == payload["title"]
    assert data["body"] == payload["body"]
    assert data["userId"] == payload["userId"]
    assert "id" in data