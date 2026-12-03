from main import prepare_url


def test_prepares_example_url():
    assert prepare_url() == "https://example.com/?mode=demo"
