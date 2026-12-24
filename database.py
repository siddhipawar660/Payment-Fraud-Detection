import psycopg2
from psycopg2.extras import RealDictCursor

DB_CONFIG = {
    "host": "localhost",
    "database": "online_fraud_db",
    "user": "postgres",
    "password": "siddhi",
    "port": 5432
}


def get_connection():
    return psycopg2.connect(**DB_CONFIG)


def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id SERIAL PRIMARY KEY,
            username VARCHAR(100) NOT NULL,
            email VARCHAR(150) UNIQUE NOT NULL,
            password TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id SERIAL PRIMARY KEY,
            user_id INTEGER REFERENCES users(id),
            amount FLOAT NOT NULL,
            transaction_hour INTEGER NOT NULL,
            distance FLOAT NOT NULL,
            new_device INTEGER NOT NULL,
            failed_attempts INTEGER NOT NULL,
            prediction VARCHAR(30) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cur.close()
    conn.close()


def register_user(username, email, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO users (username, email, password)
        VALUES (%s, %s, %s)
        RETURNING id
    """, (username, email, password))

    user_id = cur.fetchone()[0]

    conn.commit()
    cur.close()
    conn.close()

    return user_id


def get_user(email):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute(
        "SELECT * FROM users WHERE email = %s",
        (email,)
    )

    user = cur.fetchone()

    cur.close()
    conn.close()

    return user


def save_transaction(user_id, amount, hour, distance,
                     new_device, failed_attempts, prediction):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO transactions
        (user_id, amount, transaction_hour, distance,
         new_device, failed_attempts, prediction)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (
        user_id, amount, hour, distance,
        new_device, failed_attempts, prediction
    ))

    conn.commit()
    cur.close()
    conn.close()


def get_transactions(user_id):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)

    cur.execute("""
        SELECT * FROM transactions
        WHERE user_id = %s
        ORDER BY created_at DESC
    """, (user_id,))

    records = cur.fetchall()

    cur.close()
    conn.close()

    return records