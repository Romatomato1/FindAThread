from app import app


def client():
    app.testing = True
    return app.test_client()


def test_index_renders_login_page():
    response = client().get("/")
    assert response.status_code == 200
    assert b"FindAThread Login" in response.data


def test_app_css_is_served():
    response = client().get("/static/css/app.css")
    assert response.status_code == 200
    assert b"--accent" in response.data
