import pytest
from src.api_client import APIClient


class TestAPIClient:
    def test_create_client(self):
        client = APIClient()
        assert client is not None

    def test_client_initialization(self):
        client = APIClient()
        assert hasattr(client, 'endpoint')