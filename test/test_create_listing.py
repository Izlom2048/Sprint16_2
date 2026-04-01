from utils.assertions import assert_status_code
from utils.response_helpers import extract_listing_id


class TestCreateListing:
    def test_create_listing_in_any_category(self, api_client, auth_token, listing_payload):
        response = api_client.create_listing(auth_token, listing_payload)

        assert_status_code(response, (200, 201))
        assert extract_listing_id(response)
