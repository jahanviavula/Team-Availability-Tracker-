from flask import Flask, render_template, redirect, url_for
import sqlite3

app = Flask(__name__)


# Database Connection
def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn


# Create Table
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS team (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            available INTEGER DEFAULT 1
        )
    ''')

    members = [
        'Jahnavi',
        'Rahul',
        'Priya',
        'Sai'
    ]

    for member in members:
        exists = cursor.execute(
            'SELECT * FROM team WHERE name=?',
            (member,)
        ).fetchone()

        if not exists:
            cursor.execute(
                'INSERT INTO team (name, available) VALUES (?, ?)',
                (member, 1)
            )

    conn.commit()
    conn.close()


init_db()


@app.route('/')
def home():

    conn = get_db_connection()

    members = conn.execute(
        'SELECT * FROM team'
    ).fetchall()

    conn.close()

    return render_template(
        'index.html',
        members=members
    )


@app.route('/toggle/<int:id>')
def toggle(id):

    conn = get_db_connection()

    member = conn.execute(
        'SELECT * FROM team WHERE id=?',
        (id,)
    ).fetchone()

    new_status = 0 if member['available'] == 1 else 1

    conn.execute(
        'UPDATE team SET available=? WHERE id=?',
        (new_status, id)
    )

    conn.commit()
    conn.close()

    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)