from utils.assertions import assert_json_value, assert_status_code


class TestSignup:
    def test_signup_new_unique_user(self, api_client, signup_payload):
        response = api_client.signup(signup_payload)

        assert_status_code(response, (200, 201))
        assert_json_value(response, "user.email", signup_payload["email"])

    def test_signup_existing_user(self, api_client, registered_user):
        response = api_client.signup(registered_user["payload"])

        assert_status_code(response, 400)
