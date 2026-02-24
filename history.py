from database import get_db_connection

def get_history(username):
    db = get_db_connection()
    cur = db.cursor()

    cur.execute("""
        SELECT
            acc_type     AS Account,
            action       AS Action,
            amount       AS Amount,
            time         AS Time
        FROM transactions
        WHERE username = %s
        ORDER BY time DESC
    """, (username,))

    history = cur.fetchall()
    db.close()
    return history
