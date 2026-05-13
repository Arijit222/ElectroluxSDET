import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


class APIClient:
    """
    Centralises the base URL and common header
    """

    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})

    def get_posts(self):
        return self.session.get(f"{self.base_url}/posts")

    def get_post(self, post_id):
        return self.session.get(f"{self.base_url}/posts/{post_id}")

    def create_post(self, payload):
        return self.session.post(f"{self.base_url}/posts", json=payload)

    def update_post(self, post_id, payload):
        return self.session.put(f"{self.base_url}/posts/{post_id}", json=payload)

    def delete_post(self, post_id):
        return self.session.delete(f"{self.base_url}/posts/{post_id}")
