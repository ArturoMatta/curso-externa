import os
import sys
import pytest

# Ensure project root is on the Python path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from example import app


@pytest.fixture()
def client():
    with app.test_client() as client:
        yield client


# Behaviors to test:
# 1) /calculate returns division result for valid integer n
# 2) /calculate returns 500 when n is missing
# 3) /calculate returns 500 when n is non-integer
# 4) /calculate returns 500 when n is zero (division by zero)
# 5) /calculate supports negative integers
# 6) /login prints constructed SQL and returns fixed response


def test_calculate_with_valid_n(client):
    resp = client.get('/calculate?n=2')
    assert resp.status_code == 200
    assert resp.data.decode() == '50.0'


def test_calculate_missing_n(client):
    resp = client.get('/calculate')
    assert resp.status_code == 500
    assert 'Server error' in resp.data.decode()


def test_calculate_non_integer_n(client):
    resp = client.get('/calculate?n=abc')
    assert resp.status_code == 500
    assert 'Server error' in resp.data.decode()


def test_calculate_zero_n(client):
    resp = client.get('/calculate?n=0')
    assert resp.status_code == 500
    assert 'Server error' in resp.data.decode()


def test_calculate_negative_n(client):
    resp = client.get('/calculate?n=-4')
    assert resp.status_code == 200
    assert resp.data.decode() == '-25.0'


def test_login_constructs_sql_and_returns_message(client, capsys):
    resp = client.post('/login', data={'username': 'alice'})
    assert resp.status_code == 200
    assert resp.data.decode() == 'Logged in (maybe)'

    # Capture printed SQL
    captured = capsys.readouterr()
    assert "SELECT * FROM users WHERE name = 'alice'" in captured.out
