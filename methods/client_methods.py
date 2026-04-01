import requests

from urls import BASE_URL, CREATE_LISTING_URL, DELETE_LISTING_URL, SIGNIN_URL, SIGNUP_URL


class DeskApiClient:
    def __init__(self, base_url=BASE_URL, session=None):
        self.base_url = base_url.rstrip("/")
        self.session = session or requests.Session()

    def _build_url(self, path):
        return f"{self.base_url}/{path.lstrip('/')}"

    def _request(self, method, path, **kwargs):
        return self.session.request(method, self._build_url(path), **kwargs)

    @staticmethod
    def _multipart_fields(payload):
        return {key: (None, str(value)) for key, value in payload.items()}

    @staticmethod
    def _extract_token_value(token):
        if isinstance(token, dict):
            return token.get("access_token") or token.get("token") or ""
        return token

    def _auth_headers(self, token):
        access_token = self._extract_token_value(token)
        return {"Authorization": f"Bearer {access_token}"}

    def signup(self, payload):
        return self._request(
            "POST",
            SIGNUP_URL,
            json=payload,
        )

    def signin(self, payload):
        return self._request(
            "POST",
            SIGNIN_URL,
            json=payload,
        )

    def create_listing(self, token, payload):
        return self._request(
            "POST",
            CREATE_LISTING_URL,
            headers=self._auth_headers(token),
            files=self._multipart_fields(payload),
        )

    def delete_listing(self, token, listing_id):
        return self._request(
            "DELETE",
            DELETE_LISTING_URL.format(listing_id=listing_id),
            headers=self._auth_headers(token),
        )
