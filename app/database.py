from config import db

def save_message(session_id, sender, content, audio=None):
    conn = db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO messages(session_id, sender, content, audio)
        VALUES (%s, %s, %s, %s)
    """, (session_id, sender, content, audio))
    conn.commit()
    conn.close()

def start_session(user_id):
    conn = db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO sessions(user_id) VALUES (%s) RETURNING id
    """, (user_id,))
    sid = cur.fetchone()[0]
    conn.commit()
    conn.close()
    return sid
