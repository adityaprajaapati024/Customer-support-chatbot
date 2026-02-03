from db import get_db

def find_answer(user_msg):
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM faqs")
    faqs = cursor.fetchall()

    cursor.close()
    db.close()

    for faq in faqs:
        if faq["keyword"] in user_msg:
            return faq["answer"]

    return None
