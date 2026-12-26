import pytest
import unittest.mock as mock
import source.service as service

@mock.patch("source.service.get_user_from_database")
def test_get_user_from_database(mock_get_user):
    mock_get_user.return_value = "Mocked Alice"
    user_name = service.get_user_from_database(1)

    assert user_name == "Mocked Alice"

# The test_get_users_from_api_success function is a unit test that uses mocking to simulate a successful API response when calling the get_users_from_api function. It patches the requests.get method to return a mock response with a status code of 200 and a JSON payload containing user data. The test then asserts that the returned data matches the expected mocked data.
@mock.patch("source.service.requests.get")
def test_get_users_from_api_success(mock_get):
    mock_response = mock.Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [{"id": 1, "name": "John Doe"}]
    mock_get.return_value = mock_response
    data = service.get_users_from_api()
    assert data == [{"id": 1, "name": "John Doe"}]

# The test_get_users_from_api_failure function is a unit test that uses mocking to simulate a failed API response when calling the get_users_from_api function. It patches the requests.get method to return a mock response with a status code of 404, indicating that the requested resource was not found. The test then asserts that calling the get_users_from_api function raises an HTTPError, which is the expected behavior when the API request fails.
@mock.patch("source.service.requests.get")
def test_get_users_from_api_failure(mock_get):
    mock_response = mock.Mock()
    mock_response.status_code = 404 # Simulate a failed API response
    mock_get.return_value = mock_response
    with pytest.raises(service.requests.HTTPError):
        service.get_users_from_api()