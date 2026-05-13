"""
API Tests for JSONPlaceholder /posts endpoint.

Covers:
  - GET all posts
  - GET single post
  - POST create post
  - PUT update post
  - DELETE post
  - Negative: GET non-existent post (404)

Unit tests for the APIClient helper are included at the bottom.
"""
import pytest
from api_tests.utils.api_client import APIClient


# ──────────────────────────────────────────────────────────────
# Fixtures
# ──────────────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def client():
    return APIClient()


VALID_POST_ID = 1
INVALID_POST_ID = 99999

NEW_POST_PAYLOAD = {
    "title": "Automated Test Post",
    "body": "This post was created by a pytest suite.",
    "userId": 1,
}


# ──────────────────────────────────────────────────────────────
# Positive Tests
# ──────────────────────────────────────────────────────────────

class TestGetAllPosts:
    """GET /posts — retrieve list of all posts."""

    @pytest.mark.positive
    @pytest.mark.api
    def test_status_code_is_200(self, client):
        response = client.get_posts()
        assert response.status_code == 200, (
            f"Expected 200, got {response.status_code}"
        )

    @pytest.mark.positive
    @pytest.mark.api
    def test_response_is_a_list(self, client):
        response = client.get_posts()
        data = response.json()
        assert isinstance(data, list), "Response body should be a JSON array"

    @pytest.mark.positive
    @pytest.mark.api
    def test_returns_100_posts(self, client):
        response = client.get_posts()
        data = response.json()
        assert len(data) == 100, f"Expected 100 posts, got {len(data)}"

    @pytest.mark.positive
    @pytest.mark.api
    def test_each_post_has_required_fields(self, client):
        response = client.get_posts()
        required_fields = {"id", "userId", "title", "body"}
        for post in response.json():
            missing = required_fields - post.keys()
            assert not missing, f"Post {post.get('id')} missing fields: {missing}"

    @pytest.mark.positive
    @pytest.mark.api
    def test_content_type_is_json(self, client):
        response = client.get_posts()
        assert "application/json" in response.headers.get("Content-Type", ""), (
            "Content-Type header should contain application/json"
        )


class TestGetSinglePost:
    """GET /posts/{id} — retrieve a specific post."""

    @pytest.mark.positive
    @pytest.mark.api
    def test_status_code_is_200(self, client):
        response = client.get_post(VALID_POST_ID)
        assert response.status_code == 200

    @pytest.mark.positive
    @pytest.mark.api
    def test_correct_post_id_returned(self, client):
        response = client.get_post(VALID_POST_ID)
        data = response.json()
        assert data["id"] == VALID_POST_ID

    @pytest.mark.positive
    @pytest.mark.api
    def test_post_fields_are_correct_types(self, client):
        response = client.get_post(VALID_POST_ID)
        data = response.json()
        assert isinstance(data["id"], int)
        assert isinstance(data["userId"], int)
        assert isinstance(data["title"], str)
        assert isinstance(data["body"], str)

    @pytest.mark.positive
    @pytest.mark.api
    def test_title_is_not_empty(self, client):
        response = client.get_post(VALID_POST_ID)
        data = response.json()
        assert data["title"].strip() != "", "Post title should not be empty"


class TestCreatePost:
    """POST /posts — create a new post."""

    @pytest.mark.positive
    @pytest.mark.api
    def test_status_code_is_201(self, client):
        response = client.create_post(NEW_POST_PAYLOAD)
        assert response.status_code == 201, (
            f"Expected 201 Created, got {response.status_code}"
        )

    @pytest.mark.positive
    @pytest.mark.api
    def test_response_contains_new_id(self, client):
        response = client.create_post(NEW_POST_PAYLOAD)
        data = response.json()
        assert "id" in data, "Response should include the new post id"

    @pytest.mark.positive
    @pytest.mark.api
    def test_response_echoes_payload(self, client):
        response = client.create_post(NEW_POST_PAYLOAD)
        data = response.json()
        assert data["title"] == NEW_POST_PAYLOAD["title"]
        assert data["body"] == NEW_POST_PAYLOAD["body"]
        assert data["userId"] == NEW_POST_PAYLOAD["userId"]


class TestUpdatePost:
    """PUT /posts/{id} — replace a post."""

    @pytest.mark.positive
    @pytest.mark.api
    def test_status_code_is_200(self, client):
        payload = {"id": 1, "title": "Updated Title", "body": "Updated body.", "userId": 1}
        response = client.update_post(VALID_POST_ID, payload)
        assert response.status_code == 200

    @pytest.mark.positive
    @pytest.mark.api
    def test_updated_title_is_reflected(self, client):
        updated_title = "My Updated Title"
        payload = {"id": 1, "title": updated_title, "body": "Some body.", "userId": 1}
        response = client.update_post(VALID_POST_ID, payload)
        data = response.json()
        assert data["title"] == updated_title


class TestDeletePost:
    """DELETE /posts/{id} — remove a post."""

    @pytest.mark.positive
    @pytest.mark.api
    def test_status_code_is_200(self, client):
        response = client.delete_post(VALID_POST_ID)
        assert response.status_code == 200

    @pytest.mark.positive
    @pytest.mark.api
    def test_response_body_is_empty_object(self, client):
        response = client.delete_post(VALID_POST_ID)
        assert response.json() == {}, "Delete should return an empty object"


# ──────────────────────────────────────────────────────────────
# Negative Tests
# ──────────────────────────────────────────────────────────────

class TestNegativeCases:
    """Negative test cases — invalid inputs and missing resources."""

    @pytest.mark.negative
    @pytest.mark.api
    def test_get_nonexistent_post_returns_404(self, client):
        """Requesting a post ID that doesn't exist should return 404."""
        response = client.get_post(INVALID_POST_ID)
        assert response.status_code == 404, (
            f"Expected 404 for post id {INVALID_POST_ID}, got {response.status_code}"
        )

    @pytest.mark.negative
    @pytest.mark.api
    def test_create_post_with_empty_payload_still_returns_201(self, client):
        """
        JSONPlaceholder is a mock — it accepts empty payloads.
        This test documents the API's lenient behaviour.
        """
        response = client.create_post({})
        assert response.status_code == 201

    @pytest.mark.negative
    @pytest.mark.api
    def test_update_nonexistent_post_returns_500(self, client):
        """PUT on a non-existent resource returns 500 on JSONPlaceholder."""
        payload = {"title": "Ghost Post", "body": "Doesn't exist.", "userId": 1}
        response = client.update_post(INVALID_POST_ID, payload)
        assert response.status_code == 500, (
            f"Expected 500 for updating missing post, got {response.status_code}"
        )


# ──────────────────────────────────────────────────────────────
# Unit Tests for APIClient
# ──────────────────────────────────────────────────────────────

class TestAPIClientUnit:
    """Unit tests that verify APIClient constructs URLs correctly."""

    def test_base_url_is_set(self):
        c = APIClient()
        assert c.base_url == "https://jsonplaceholder.typicode.com"

    def test_session_has_json_content_type(self):
        c = APIClient()
        assert c.session.headers.get("Content-Type") == "application/json"
