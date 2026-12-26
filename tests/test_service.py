import pytest
import unittest.mock as mock
import source.service as service

@mock.patch("source.service.get_user_from_database")
def test_get_user_from_database(mock_get_user):
    mock_get_user.return_value = "Mocked Alice"
    user_name = service.get_user_from_database(1)

    assert user_name == "Mocked Alice"