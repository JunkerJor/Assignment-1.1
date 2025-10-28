import sqlite3

#connect to database and create there a table, if none exists with the columns: id, userid, title and body
def create_database(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(
        ''' CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        userid INTEGER,
        title TEXT NOT NULL,
        body TEXT NOT NULL
    )
    ''')
    conn.commit()
    conn.close()

# Function to insert data into the table and the in the right columns
def insert_posts(db_name, data):
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()
        posts_to_insert = []
        for post in data:
            userid = post.get("userId")
            title = post.get('title')
            body = post.get('body')
            posts_to_insert.append((userid, title, body))
        cursor.executemany(
        "INSERT INTO posts (userid, title, body) VALUES (?, ?, ?)",
        posts_to_insert
        )
        conn.commit()
        conn.close()