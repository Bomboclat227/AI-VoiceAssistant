from config import db

def cleanup_messages(days_old=30):
    conn = db()
    cur = conn.cursor()
    cur.execute("""
        DELETE FROM messages
        WHERE created_at < NOW() - INTERVAL '%s days'
    """, (days_old,))
    conn.commit()
    conn.close()
    print(f"Сообщения старше {days_old} дней удалены")

if __name__ == "__main__":
    cleanup_messages()
