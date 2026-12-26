import pytest
import unittest.mock as mock
import source.service as service

@mock.patch("source.service.get_user_from_database")
def test_get_user_from_database(mock_get_user):
    mock_get_user.return_value = "Mocked Alice"
    user_name = service.get_user_from_database(1)

    assert user_name == "Mocked Alice"

@mock.patch("source.service.requests.get")
def test_get_users_from_api_success(mock_get):
    mock_response = mock.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [{"id": 1, "name": "John Doe"}]
    mock_get.return_value = mock_response
    data = service.get_users_from_api()
    assert data == [{"id": 1, "name": "John Doe"}]