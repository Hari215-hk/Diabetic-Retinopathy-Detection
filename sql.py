import psycopg2 as db

hostname = 'localhost'
database = 'Streamlit'
username = 'postgres'
pwd = '123456'
port = 5432

conn = None
cur = None

try:
    # Connect to the PostgreSQL database
    conn = db.connect(
        host=hostname,
        dbname=database,
        user=username,
        password=pwd,
        port=port
    )
    cur = conn.cursor()

    # Set the client encoding
    conn.set_client_encoding('UTF8')

    def insertRow(name, age, email, report):
        insert_script = '''INSERT INTO patients (name, age, email, report, no_of_visits)
                           VALUES (%s, %s, %s, %s, 1)'''
        insertvalues = (name, age, email, report)
        cur.execute(insert_script, insertvalues)
        conn.commit()

    def isExist(email):
        script = '''SELECT email FROM patients WHERE email = %s'''
        cur.execute(script, (email,))
        return cur.fetchone() is not None

    def updateRow(email, visits, report):
        script = '''UPDATE patients
                    SET report = %s, no_of_visits = %s
                    WHERE email = %s'''
        cur.execute(script, (report, visits + 1, email))
        conn.commit()

    def getReport(email):
        
        script = '''SELECT report, no_of_visits FROM patients WHERE email = %s'''
        cur.execute(script, (email,))
        return cur.fetchone()

except Exception as err:
    print(f"Database error: {err}")