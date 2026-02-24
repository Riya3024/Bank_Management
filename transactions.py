from database import get_db_connection

# ------------------ VALIDATION ------------------
def valid_amount(amount):
    return amount > 0 and amount % 100 == 0


# ------------------ USER SUGGESTIONS ------------------
def get_users(exclude_user):
    db = get_db_connection()
    cur = db.cursor()
    cur.execute(
        "SELECT username FROM users WHERE username != %s",
        (exclude_user,)
    )
    users = [u[0] for u in cur.fetchall()]
    db.close()
    return users


# ------------------ DEPOSIT ------------------
def deposit(username, account, amount, years=0):
    if not valid_amount(amount):
        return "❌ Amount must be multiple of 100"

    db = get_db_connection()
    cur = db.cursor()

    try:
        db.start_transaction()

        cur.execute("""
            UPDATE accounts
            SET balance = balance + %s,
                years = %s
            WHERE username = %s AND account_type = %s
        """, (amount, years, username, account))

        db.commit()
        return "✅ Deposit successful"

    except Exception as e:
        db.rollback()
        return f"❌ Deposit failed: {e}"

    finally:
        db.close()


        

# ------------------ WITHDRAW ------------------
def withdraw(username, account, amount):
    if not valid_amount(amount):
        return "❌ Amount must be a positive multiple of 100"

    db = get_db_connection()
    cur = db.cursor()

    try:
        db.start_transaction()

        cur.execute("""
            SELECT balance FROM accounts
            WHERE username = %s AND account_type = %s
        """, (username, account))

        row = cur.fetchone()
        if not row:
            raise Exception("Account not found")

        balance = row[0]
        if balance < amount:
            raise Exception("Insufficient balance")

        cur.execute("""
            UPDATE accounts
            SET balance = balance - %s
            WHERE username = %s AND account_type = %s
        """, (amount, username, account))

        db.commit()
        return "✅ Withdrawal successful"

    except Exception as e:
        db.rollback()
        return f"❌ Withdrawal failed: {e}"

    finally:
        db.close()


# ------------------ TRANSFER ------------------
def transfer(sender, receiver, account, amount):
    if sender == receiver:
        return "❌ Cannot transfer to same account"

    if not valid_amount(amount):
        return "❌ Amount must be a positive multiple of 100"

    db = get_db_connection()
    cur = db.cursor()

    try:
        db.start_transaction()

        # Sender balance
        cur.execute("""
            SELECT balance FROM accounts
            WHERE username = %s AND account_type = %s
        """, (sender, account))
        sender_balance = cur.fetchone()

        if not sender_balance:
            raise Exception("Sender account not found")

        if sender_balance[0] < amount:
            raise Exception("Insufficient balance")

        # Deduct sender
        cur.execute("""
            UPDATE accounts
            SET balance = balance - %s
            WHERE username = %s AND account_type = %s
        """, (amount, sender, account))

        # Add receiver
        cur.execute("""
            UPDATE accounts
            SET balance = balance + %s
            WHERE username = %s AND account_type = %s
        """, (amount, receiver, account))

        if cur.rowcount == 0:
            raise Exception("Receiver account not found")

        db.commit()
        return "✅ Transfer successful"

    except Exception as e:
        db.rollback()
        return f"❌ Transfer failed: {e}"

    finally:
        db.close()
