import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app


def test_home_page():
    tester = app.test_client()
    response = tester.get('/', content_type='text/html')

    assert response.status_code == 200
    assert b"Hello DevOps!" in response.data
