import pytest

from data import LISTING_PAYLOAD, SIGNIN_PAYLOAD_TEMPLATE, SIGNUP_PAYLOAD_TEMPLATE
from methods.client_methods import DeskApiClient
from utils.email_generator import generate_unique_email
from utils.response_helpers import extract_listing_id, extract_token


@pytest.fixture
def api_client():
    return DeskApiClient()


@pytest.fixture
def signup_payload():
    payload = SIGNUP_PAYLOAD_TEMPLATE.copy()
    payload["email"] = generate_unique_email()
    return payload


@pytest.fixture
def registered_user(api_client, signup_payload):
    signup_response = api_client.signup(signup_payload)
    return {
        "payload": signup_payload,
        "response": signup_response,
    }


@pytest.fixture
def signin_payload(registered_user):
    payload = SIGNIN_PAYLOAD_TEMPLATE.copy()
    payload["email"] = registered_user["payload"]["email"]
    return payload


@pytest.fixture
def auth_token(api_client, signin_payload):
    response = api_client.signin(signin_payload)
    return extract_token(response)


@pytest.fixture
def listing_payload():
    return LISTING_PAYLOAD.copy()


@pytest.fixture
def created_listing(api_client, auth_token, listing_payload):
    response = api_client.create_listing(auth_token, listing_payload)
    listing_id = extract_listing_id(response)
    return {
        "id": listing_id,
        "token": auth_token,
        "payload": listing_payload,
        "response": response,
        "body": response.json(),
    }
