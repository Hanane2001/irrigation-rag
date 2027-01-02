from unittest.mock import MagicMock, patch
import pytest
from app.modules.auth.service import register_user, authenticate_user, login_user

@patch("app.modules.auth.service.hash_password")
def test_register_user_success(mock_hash):
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None
    mock_hash.return_value = "hashed_password"
    result = register_user(db, "test@example.com", "password123")
    assert result.email == "test@example.com"
    assert result.hashed_password == "hashed_password"
    db.add.assert_called_once()
    db.commit.assert_called_once()
    db.refresh.assert_called_once()

def test_register_user_email_exists():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = MagicMock()
    with pytest.raises(ValueError, match="Email already registered"):
        register_user(db, "test@example.com", "password123")
    db.add.assert_not_called()
    db.commit.assert_not_called()

@patch("app.modules.auth.service.verify_password")
def test_authenticate_user_success(mock_verify):
    db = MagicMock()
    user = MagicMock()
    user.is_active = True
    user.hashed_password = "hashed_password"
    db.query.return_value.filter.return_value.first.return_value = user
    mock_verify.return_value = True
    result = authenticate_user(db, "test@example.com", "password123")
    assert result == user

def test_authenticate_user_not_found():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None
    result = authenticate_user(db, "test@example.com", "password123")
    assert result is None

@patch("app.modules.auth.service.verify_password")
def test_authenticate_user_wrong_password(mock_verify):
    db = MagicMock()
    user = MagicMock()
    user.hashed_password = "hashed_password"
    db.query.return_value.filter.return_value.first.return_value = user
    mock_verify.return_value = False
    result = authenticate_user(db, "test@example.com", "wrong_password")
    assert result is None

@patch("app.modules.auth.service.verify_password")
def test_authenticate_user_inactive(mock_verify):
    db = MagicMock()
    user = MagicMock()
    user.is_active = False
    user.hashed_password = "hashed_password"
    db.query.return_value.filter.return_value.first.return_value = user
    mock_verify.return_value = True
    result = authenticate_user(db, "test@example.com", "password123")
    assert result is None

@patch("app.modules.auth.service.create_access_token")
@patch("app.modules.auth.service.authenticate_user")
def test_login_user_success(mock_authenticate, mock_token):
    db = MagicMock()
    user = MagicMock()
    user.id = 1
    mock_authenticate.return_value = user
    mock_token.return_value = "fake_jwt_token"
    result = login_user(db, "test@example.com", "password123")
    assert result == {
        "access_token": "fake_jwt_token",
        "token_type": "bearer",
    }

@patch("app.modules.auth.service.authenticate_user")
def test_login_user_failure(mock_authenticate):
    db = MagicMock()
    mock_authenticate.return_value = None
    result = login_user(db, "test@example.com", "wrong_password")
    assert result is None