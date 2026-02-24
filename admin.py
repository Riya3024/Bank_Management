from database import get_db_connection

def view_all():
    db = get_db_connection()
    cur = db.cursor()
    cur.execute("SELECT username, account_type, balance FROM accounts")
    data = cur.fetchall()
    db.close()
    return data

def admin_stats():
    db = get_db_connection()
    cur = db.cursor()

    cur.execute("SELECT COUNT(*) FROM users WHERE role='user'")
    total_users = cur.fetchone()[0]

    cur.execute("SELECT SUM(balance) FROM accounts")
    total_balance = cur.fetchone()[0] or 0

    db.close()
    return total_users, total_balance
