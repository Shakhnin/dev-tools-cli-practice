from requests import Request


def prepare_url():
    """Build the example URL without sending a network request."""
    request = Request("GET", "https://example.com/", params={"mode": "demo"})
    return request.prepare().url


if __name__ == "__main__":
    print(f"Учебное приложение готово: {prepare_url()}")
