import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_homepage(client):
    response = client.get("/")
    assert response.status_code == 200


def test_collection(client):
    response = client.get("/collection")
    assert response.status_code == 200


def test_shipping(client):
    response = client.get("/livraison")
    assert response.status_code == 200


def test_cart(client):
    response = client.get("/panier")
    assert response.status_code == 200


def test_invalid_product(client):
    response = client.get("/produit/nonexistent-product")
    assert response.status_code == 404
