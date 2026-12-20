import pytest


def test_get_existing_post(api_client):

    response = api_client["session"].get(
        f'{api_client["base_url"]}/posts/1',
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert isinstance(data["userId"], int)
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)


def test_get_all_posts(api_client):

    response = api_client["session"].get(
        f'{api_client["base_url"]}/posts',
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0


@pytest.mark.parametrize("post_id", [1, 2, 3, 10, 50])
def test_get_posts_by_id(api_client, post_id):

    response = api_client["session"].get(
        f'{api_client["base_url"]}/posts/{post_id}',
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["id"] == post_id




def test_get_non_existing_post(api_client):

    response = api_client["session"].get(
        f'{api_client["base_url"]}/posts/999999',
        timeout=10
    )

    assert response.status_code == 404