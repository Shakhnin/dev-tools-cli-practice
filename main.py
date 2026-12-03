from requests import Request


def prepare_url():
    request = Request("GET", "https://example.com/", params={"mode": "demo"})
    return request.prepare().url


if __name__ == "__main__":
    print(f"Учебное приложение готово: {prepare_url()}")
