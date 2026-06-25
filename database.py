import sqlite3
import pandas as pd
import json

DB_NAME = "answers.db"


def create_db():
    print("Creating database...")

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users_answers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        username TEXT,
        answers TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()

    print("Database created.")


def save_user_answers(user_id, username, answers_dict):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO users_answers
    (user_id, username, answers)
    VALUES (?, ?, ?)
    """, (
        user_id,
        username,
        json.dumps(answers_dict, ensure_ascii=False)
    ))

    conn.commit()
    conn.close()


def export_to_excel():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT user_id, username, answers, created_at
    FROM users_answers
    """)

    rows = cursor.fetchall()

    if not rows:
        conn.close()
        return None

    result = []

    for user_id, username, answers_json, created_at in rows:

        row = {
            "user_id": user_id,
            "username": username,
            "Дата": created_at
        }

        answers = json.loads(answers_json)

        for key, value in answers.items():
            row[key] = value

        result.append(row)

    df = pd.DataFrame(result)

    file_name = "answers.xlsx"
    df.to_excel(file_name, index=False)

    conn.close()

    return file_name


def clear_database():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("DELETE FROM users_answers")

    conn.commit()
    conn.close()