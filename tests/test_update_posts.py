def test_update_post(api_client):

    payload = {
        "id": 1,
        "userId": 1,
        "title": "Updated title",
        "body": "Updated body"
    }

    response = api_client["session"].put(
        f'{api_client["base_url"]}/posts/1',
        json=payload,
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["title"] == "Updated title"
    assert data["body"] == "Updated body"