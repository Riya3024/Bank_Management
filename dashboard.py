from database import get_db_connection
from saving import SavingAccount
from fixed import FixedAccount
from recurring import RecurringAccount

def get_balances(username):
    db = get_db_connection()
    cur = db.cursor()
    cur.execute("""
        SELECT account_type, balance, years
        FROM accounts
        WHERE username=%s
    """, (username,))
    data = cur.fetchall()
    db.close()
    return data

def calculate_interest(acc, bal, years):
    if acc == "saving":
        return SavingAccount.interest_amount(bal)
    if acc == "fixed":
        return FixedAccount.maturity(bal, years)
    if acc == "recurring":
        months = years * 12
        if months == 0:
         return 0
        return RecurringAccount.maturity(bal // months, months)
