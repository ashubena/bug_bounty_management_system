import random
from faker import Faker
from datetime import timedelta
import oracledb
from db import create_connection
fake = Faker()

def _insert_returning(cursor, sql_with_returning, params):
    out_id = cursor.var(int)
    cursor.execute(sql_with_returning, (*params, out_id))
    return out_id.getvalue()[0]

def generate_data():
    conn = create_connection()
    if not conn:
        print('Failed to connect to the database. Check db.py settings.')
        return
    cursor = conn.cursor()
    print('1/5 Generating Companies (50)...')
    for _ in range(50):
        user_id = _insert_returning(cursor, 'INSERT INTO Users (name, email, password, role) VALUES (:1, :2, :3, :4) RETURNING user_id INTO :5', (fake.company(), fake.unique.company_email(), 'password123', 'Company'))
        cursor.execute('INSERT INTO Companies (user_id, company_name, industry, contact_email) VALUES (:1, :2, :3, :4)', (user_id, fake.company(), random.choice(['Tech', 'Finance', 'Healthcare', 'Retail']), fake.email()))
    print('2/5 Generating Hackers (200)...')
    for _ in range(200):
        user_id = _insert_returning(cursor, 'INSERT INTO Users (name, email, password, role) VALUES (:1, :2, :3, :4) RETURNING user_id INTO :5', (fake.name(), fake.unique.email(), 'password123', 'Hacker'))
        cursor.execute('INSERT INTO Hackers (user_id, reputation_points) VALUES (:1, :2)', (user_id, random.randint(0, 5000)))
    cursor.execute('SELECT company_id FROM Companies')
    company_ids = [row[0] for row in cursor.fetchall()]
    print('3/5 Generating Programs (100)...')
    for _ in range(100):
        start_date = fake.date_between(start_date='-1y', end_date='today')
        end_date = start_date + timedelta(days=random.randint(30, 365))
        cursor.execute('INSERT INTO Programs (company_id, title, description, reward_range, start_date, end_date) VALUES (:1, :2, :3, :4, :5, :6)', (random.choice(company_ids), f'{fake.catch_phrase()} Bug Bounty', fake.text(), f'${random.randint(100, 1000)} - ${random.randint(2000, 10000)}', start_date, end_date))
    cursor.execute('SELECT program_id FROM Programs')
    program_ids = [row[0] for row in cursor.fetchall()]
    cursor.execute('SELECT hacker_id FROM Hackers')
    hacker_ids = [row[0] for row in cursor.fetchall()]
    print('4/5 Generating Submissions (1100)...')
    for _ in range(1100):
        status = random.choice(['Pending', 'Approved', 'Rejected'])
        severity = random.choice(['Low', 'Medium', 'High', 'Critical'])
        sub_date = fake.date_between(start_date='-1y', end_date='today')
        cursor.execute('INSERT INTO Submissions (program_id, hacker_id, vulnerability_type, severity, description, submission_date, status) VALUES (:1, :2, :3, :4, :5, :6, :7)', (random.choice(program_ids), random.choice(hacker_ids), random.choice(['XSS', 'SQLi', 'CSRF', 'RCE', 'IDOR']), severity, fake.text(), sub_date, status))
    print('5/5 Generating Rewards (up to 500)...')
    cursor.execute("SELECT submission_id FROM Submissions WHERE status = 'Approved' FETCH FIRST 500 ROWS ONLY")
    for sub_id, in cursor.fetchall():
        pay_status = random.choice(['Pending', 'Paid'])
        pay_date = fake.date_between(start_date='-1y', end_date='today') if pay_status == 'Paid' else None
        cursor.execute('INSERT INTO Rewards (submission_id, amount, payment_status, payment_date) VALUES (:1, :2, :3, :4)', (sub_id, random.randint(100, 5000), pay_status, pay_date))
    cursor.execute('INSERT INTO Users (name, email, password, role) VALUES (:1, :2, :3, :4)', ('System Admin', 'admin@bugbounty.com', 'admin123', 'Admin'))
    conn.commit()
    cursor.close()
    conn.close()
    print('SUCCESS: Realistic dummy dataset generated!')
if __name__ == '__main__':
    generate_data()
