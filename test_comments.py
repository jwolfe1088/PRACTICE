import pytest
import sqlite3

def test_row_count(loaded_comments_db, comments_json):
    loaded_count = loaded_comments_db.execute("SELECT COUNT(*) FROM comments").fetchone()
    json_count = len(comments_json)
    assert loaded_count[0] == json_count


def test_row_one_email(loaded_comments_db, comments_json):
    json_email = [comment["email"] for comment in comments_json if comment["id"] == 1]
    loaded_email = loaded_comments_db.execute("SELECT email FROM comments WHERE id = 1").fetchone()
    assert loaded_email[0] == json_email[0]
    