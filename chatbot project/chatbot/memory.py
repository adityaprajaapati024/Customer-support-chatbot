from db import get_db

def save_chat(user_id, message, reply):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO chat_history (user_id, message, reply) VALUES (%s,%s,%s)",
        (user_id, message, reply)
    )

    db.commit()
    cursor.close()
    db.close()

def get_history(user_id):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute(
        "SELECT message, reply FROM chat_history WHERE user_id=%s ORDER BY id",
        (user_id,)
    )

    data = cursor.fetchall()
    cursor.close()
    db.close()

    return data
