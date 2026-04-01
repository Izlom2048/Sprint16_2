def extract_token(response):
    body = response.json()
    return body.get("access_token") or body.get("token")


def extract_listing_id(response):
    body = response.json()

    for key in ("id", "_id", "listingId"):
        if body.get(key):
            return body[key]

    nested_objects = (
        body.get("data"),
        body.get("listing"),
        body.get("item"),
    )

    for nested in nested_objects:
        if isinstance(nested, dict):
            for key in ("id", "_id", "listingId"):
                if nested.get(key):
                    return nested[key]

    raise AssertionError(f"Listing id not found in response body: {body}")
