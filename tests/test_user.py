from fastapi.testclient import TestClient


users = [
    {"id": 1, "name": "Ivan Ivanov", "age": 20, "male": True},
    {"id": 2, "name": "Petr Petrov", "age": 21, "male": True},
]


def test_get_existed_user(client: TestClient):
    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
    assert response.json() == users[0]


def test_get_unexisted_user(client: TestClient):
    response = client.get("/api/v1/users/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_get_all_users(client: TestClient):
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert sorted(response.json(), key=lambda user: user["id"]) == users


def test_create_user(client: TestClient):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Alexander Sidorov", "age": 19, "male": True},
    )
    assert response.status_code == 201
    assert response.json() == 3

    response = client.get("/api/v1/users/3")
    assert response.status_code == 200
    assert response.json() == {
        "id": 3,
        "name": "Alexander Sidorov",
        "age": 19,
        "male": True,
    }


def test_update_user(client: TestClient):
    response = client.put(
        "/api/v1/users/1",
        json={"name": "Ivan Ivanovich Ivanov", "age": 22},
    )
    assert response.status_code == 204
    assert response.text == ""

    response = client.get("/api/v1/users/1")
    assert response.status_code == 200
    assert response.json() == {
        "id": 1,
        "name": "Ivan Ivanovich Ivanov",
        "age": 22,
        "male": True,
    }


def test_delete_user(client: TestClient):
    response = client.delete("/api/v1/users", params={"user_id": 2})
    assert response.status_code == 204
    assert response.text == ""

    response = client.get("/api/v1/users/2")
    assert response.status_code == 404
    assert response.json() == {"detail": "User not found"}


def test_create_user_with_negative_age(client: TestClient):
    response = client.post(
        "/api/v1/users/",
        json={"name": "Test User", "age": -1, "male": True},
    )
    assert response.status_code == 422
