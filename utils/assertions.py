def assert_status_code(response, expected_status):
    if isinstance(expected_status, tuple):
        assert response.status_code in expected_status, response.text
    else:
        assert response.status_code == expected_status, response.text


def assert_json_value(response, key, expected_value):
    body = response.json()
    value = body

    for part in key.split("."):
        value = value[part]

    assert value == expected_value, body