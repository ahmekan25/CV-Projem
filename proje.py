from flask import Flask, render_template
import psycopg2
import psycopg2.extras

app = Flask(__name__)

DB_HOST = "localhost"
DB_NAME = "final_cv"
DB_USER = "postgres"
DB_PASS = "qwerty" 

def get_db_connection():
    return psycopg2.connect(host=DB_HOST, database=DB_NAME, user=DB_USER, password=DB_PASS)

@app.route('/')
def index():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=psycopg2.extras.DictCursor)
    cur.execute('SELECT * FROM general_info LIMIT 1;')
    info = cur.fetchone()
    cur.execute('SELECT * FROM education ORDER BY id ASC;')
    edu = cur.fetchall()
    cur.execute('SELECT * FROM jobs ORDER BY id DESC;')
    jobs = cur.fetchall()
    cur.execute('SELECT * FROM skills ORDER BY id ASC;')
    skills = cur.fetchall()
    cur.execute('SELECT * FROM hobbies ORDER BY id ASC;')
    hob = cur.fetchall()
    cur.execute('SELECT * FROM certificates ORDER BY id ASC;')
    cert = cur.fetchall()
    cur.close()
    conn.close()
    return render_template('tasarim.html', info=info, edu=edu, jobs=jobs, skills=skills, hob=hob, cert=cert)

if __name__ == '__main__':
    app.run(debug=True)