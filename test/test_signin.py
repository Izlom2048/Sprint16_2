from utils.assertions import assert_status_code
from utils.response_helpers import extract_token


class TestSignin:
    def test_signin_registered_user(self, api_client, signin_payload):
        response = api_client.signin(signin_payload)

        assert_status_code(response, 201)
        assert extract_token(response)
