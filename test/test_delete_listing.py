from utils.assertions import assert_status_code


class TestDeleteListing:
    def test_owner_can_delete_listing(self, api_client, created_listing):
        response = api_client.delete_listing(created_listing["token"], created_listing["id"])

        assert_status_code(response, (200, 204))
