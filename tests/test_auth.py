import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True

    with app.test_client() as client:
        yield client

def test_login_page(client):
    response = client.get('/')

    assert response.status_code == 200
    assert b'Australian Weather' in response.data

def test_sign_up_page(client):
    response = client.get('/sign-up')

    assert response.status_code == 200

def test_dashboard_redirect_when_logged_out(client):
    response = client.get('/dashboard')

    assert response.status_code == 302
    assert response.location == '/'

def test_dashboard_load_when_logged_in(client):
    with client.session_transaction() as session:
        session['user_id'] = 1

    response = client.get('/dashboard')

    assert response.status_code == 200

def test_logout(client):
    with client.session_transaction() as session:
        session['user_id'] = 1

    response = client.post('/logout')

    assert response.status_code == 200
    assert response.get_json()['success'] == True

    with client.session_transaction() as session:
        assert 'user_id' not in session