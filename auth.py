import hashlib, re
from database import get_db_connection

def hash_pwd(p): return hashlib.sha256(p.encode()).hexdigest()

def register(u,p,e,ph):
    if len(p)<6: return "Weak password"
    if not re.match(r"[^@]+@[^@]+\.[^@]+", e): return "Invalid email"
    if not ph.isdigit() or len(ph)!=10: return "Invalid phone"

    db=get_db_connection(); cur=db.cursor()
    try:
        db.start_transaction()
        cur.execute("INSERT INTO users VALUES(%s,%s,%s,%s,'user')",
                    (u,hash_pwd(p),e,ph))
        for acc in ["saving","fixed","recurring"]:
            cur.execute("INSERT INTO accounts(username,account_type) VALUES(%s,%s)",(u,acc))
        db.commit()
        return "Registered successfully"
    except Exception as e:
        db.rollback()
        return str(e)
    finally:
        db.close()

def login(u,p):
    db=get_db_connection(); cur=db.cursor()
    cur.execute("SELECT role FROM users WHERE username=%s AND password_hash=%s",
                (u,hash_pwd(p)))
    res=cur.fetchone()
    db.close()
    return res
