from db import get_db

def raise_ticket(user_id, issue):
    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO support_tickets (user_id, issue, status) VALUES (%s,%s,'open')",
        (user_id, issue)
    )

    db.commit()
    cursor.close()
    db.close()
