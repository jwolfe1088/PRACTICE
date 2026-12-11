import pytest
import sqlite3
import requests


@pytest.fixture(scope="session")
def comments_json():
    response = requests.get("https://jsonplaceholder.typicode.com/comments")
    return response.json()

@pytest.fixture(scope="function")
def comments_db():
    connection = sqlite3.connect(":memory:")

    connection.execute("""CREATE TABLE comments (
    id INTEGER PRIMARY KEY,
    postId INTEGER,
    name TEXT,
    email TEXT,
    body TEXT)""")
    yield connection
    connection.close()

@pytest.fixture(scope="function")
def loaded_comments_db(comments_db, comments_json):
    rows = [(comment["id"], comment["postId"], comment["name"], comment["email"], comment["body"]) for comment in comments_json]
    comments_db.executemany("""INSERT INTO comments VALUES (
    ?, ?, ?, ?, ?)""", rows)
    return comments_db





