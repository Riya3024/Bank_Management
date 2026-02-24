from database import get_server_connection, get_db_connection

# Create DB
server = get_server_connection()
cur = server.cursor()
cur.execute("CREATE DATABASE IF NOT EXISTS bankdb")
server.close()

db = get_db_connection()
cur = db.cursor()

try:
    db.start_transaction()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        username VARCHAR(50) PRIMARY KEY,
        password_hash CHAR(64),
        email VARCHAR(100),
        phone CHAR(10),
        role VARCHAR(10)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS accounts(
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50),
        account_type VARCHAR(20),
        balance INT DEFAULT 0,
        years INT DEFAULT 0,
        FOREIGN KEY(username) REFERENCES users(username)
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS transactions(
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50),
        acc_type VARCHAR(20),
        action VARCHAR(20),
        amount INT,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    cur.execute("""
    INSERT IGNORE INTO users
    VALUES('admin', SHA2('admin123',256),
           'admin@gmail.com','9999999999','admin')
    """)

    db.commit()

except Exception as e:
    db.rollback()
    print("DB Error:", e)

# Trigger
try:
    cur.execute("DROP TRIGGER IF EXISTS transaction_log")

    cur.execute("""
    CREATE TRIGGER transaction_log
    AFTER UPDATE ON accounts
    FOR EACH ROW
    BEGIN
        INSERT INTO transactions(username, acc_type, action, amount)
        VALUES(
            NEW.username,
            NEW.account_type,
            'BALANCE_UPDATE',
            NEW.balance - OLD.balance
        );
    END
    """)

    db.commit()
    print("Database + Trigger created")

except Exception as e:
    db.rollback()
    print("Trigger Error:", e)

db.close()
