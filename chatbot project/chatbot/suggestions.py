from db import get_db

def get_suggestions(user_msg):
    if not user_msg:
        return []

    db = get_db()
    cursor = db.cursor()

    words = user_msg.lower().split()
    suggestions = set()

    for word in words:
        cursor.execute(
            "SELECT question FROM faqs WHERE keyword LIKE %s LIMIT 5",
            ('%' + word + '%',)
        )
        for row in cursor.fetchall():
            suggestions.add(row[0])

    cursor.close()
    db.close()

    return list(suggestions)
