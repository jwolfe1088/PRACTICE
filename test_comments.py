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
    
@pytest.mark.parametrize("comment_id", [
    1,
    250,
    350,
    500
])
def test_row_matches_json(loaded_comments_db, comments_json, comment_id):
    json_comment = [comment for comment in comments_json if comment["id"] == comment_id][0]
    body_match = loaded_comments_db.execute("SELECT body FROM comments WHERE id = ?", (comment_id,)).fetchone()
    email_match  = loaded_comments_db.execute("SELECT email FROM comments WHERE id = ?", (comment_id,)).fetchone()
    name_match = loaded_comments_db.execute("SELECT name FROM comments WHERE id = ?", (comment_id,)).fetchone()
    postId_match = loaded_comments_db.execute("SELECT postId FROM comments WHERE id = ?", (comment_id,)).fetchone()
    assert body_match[0] == json_comment["body"]
    assert email_match[0] == json_comment["email"]
    assert name_match[0] == json_comment["name"]
    assert postId_match[0] == json_comment["postId"]