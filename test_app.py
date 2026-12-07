from app import mensaje, app


def test_mensaje():
    assert mensaje() == "Hola Mundo"


def test_inicio():
    with app.test_client() as client:
        response = client.get("/")

        assert response.status_code == 200
        assert response.data.decode() == "Hola Mundo"