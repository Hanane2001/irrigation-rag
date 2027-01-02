from unittest.mock import MagicMock
from app.modules.history.service import get_user_history, get_history_by_id

def test_get_user_history():
    db = MagicMock()
    expected_history = [MagicMock(), MagicMock()]
    db.query.return_value.filter.return_value.order_by.return_value.all.return_value = expected_history
    result = get_user_history(db, user_id=1)
    assert result == expected_history
    db.query.assert_called_once()

def test_get_history_by_id():
    db = MagicMock()
    expected_query = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = expected_query
    result = get_history_by_id(db, user_id=1, query_id=1)
    assert result == expected_query
    db.query.assert_called_once()

def test_get_history_by_id_not_found():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None
    result = get_history_by_id(db, user_id=1, query_id=9999)
    assert result is None