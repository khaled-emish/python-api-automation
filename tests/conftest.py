import pytest
import requests

BASE_URL = "https://api.jsonplaceholder.dev"


@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({
        "Accept": "application/json",
        "Content-Type": "application/json"
    })

    yield session

    session.close()


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture
def api_client(api_session, base_url):
    return {
        "session": api_session,
        "base_url": base_url
    }