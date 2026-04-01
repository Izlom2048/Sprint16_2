from uuid import uuid4


def generate_unique_email():
    return f"autotest_user_{uuid4().hex[:10]}@mail.ru"
