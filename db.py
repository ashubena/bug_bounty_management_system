import os
import oracledb
DB_CONFIG = {'user': os.getenv('ORACLE_USER', 'bugbounty'), 'password': os.getenv('ORACLE_PASSWORD', 'bugbounty'), 'dsn': f"{os.getenv('ORACLE_HOST', 'localhost')}:{os.getenv('ORACLE_PORT', '1521')}/{os.getenv('ORACLE_SERVICE', 'orclpdb1')}"}

def create_connection():
    try:
        return oracledb.connect(**DB_CONFIG)
    except oracledb.DatabaseError as e:
        print(f'Error connecting to Oracle: {e}')
        return None

def _execute_query(query, params=None):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        conn.commit()
        return True
    except oracledb.DatabaseError as e:
        print(f'Database Execution Error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def _insert_returning_id(query_with_returning, params, id_var_index):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        cursor.execute(query_with_returning, params)
        conn.commit()
        return params[id_var_index].getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'Database Insert Error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def _fetch_query(query, params=None):
    conn = create_connection()
    if not conn:
        return []
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        cols = [d[0].lower() for d in cursor.description]
        rows = cursor.fetchall()

        def _normalize(value):
            if isinstance(value, oracledb.LOB):
                return value.read()
            return value
        return [dict(zip(cols, (_normalize(v) for v in row))) for row in rows]
    except oracledb.DatabaseError as e:
        print(f'Database Fetch Error: {e}')
        return []
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def create_user(name, email, password, role):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Users (name, email, password, role) VALUES (:1, :2, :3, :4) RETURNING user_id INTO :5', (name, email, password, role, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_user error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_user_by_email(email):
    query = 'SELECT * FROM Users WHERE email = :1'
    result = _fetch_query(query, (email,))
    return result[0] if result else None

def delete_user(user_id):
    query = 'DELETE FROM Users WHERE user_id = :1'
    return _execute_query(query, (user_id,))

def create_company(user_id, company_name, industry, contact_email):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Companies (user_id, company_name, industry, contact_email) VALUES (:1, :2, :3, :4) RETURNING company_id INTO :5', (user_id, company_name, industry, contact_email, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_company error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_company_by_user_id(user_id):
    query = 'SELECT * FROM Companies WHERE user_id = :1'
    result = _fetch_query(query, (user_id,))
    return result[0] if result else None

def update_company(company_id, company_name, industry, contact_email):
    query = 'UPDATE Companies SET company_name = :1, industry = :2, contact_email = :3 WHERE company_id = :4'
    return _execute_query(query, (company_name, industry, contact_email, company_id))

def delete_company(company_id):
    query = 'DELETE FROM Companies WHERE company_id = :1'
    return _execute_query(query, (company_id,))

def create_hacker(user_id, reputation_points=0):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Hackers (user_id, reputation_points) VALUES (:1, :2) RETURNING hacker_id INTO :3', (user_id, reputation_points, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_hacker error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_hacker_by_user_id(user_id):
    query = 'SELECT * FROM Hackers WHERE user_id = :1'
    result = _fetch_query(query, (user_id,))
    return result[0] if result else None

def update_reputation(hacker_id, points_to_add):
    query = 'UPDATE Hackers SET reputation_points = reputation_points + :1 WHERE hacker_id = :2'
    return _execute_query(query, (points_to_add, hacker_id))

def create_program(company_id, title, description, reward_range, start_date, end_date):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Programs (company_id, title, description, reward_range, start_date, end_date) VALUES (:1, :2, :3, :4, :5, :6) RETURNING program_id INTO :7', (company_id, title, description, reward_range, start_date, end_date, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_program error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_programs_by_company(company_id):
    query = 'SELECT * FROM Programs WHERE company_id = :1'
    return _fetch_query(query, (company_id,))

def update_program(program_id, title, description, reward_range, start_date, end_date):
    query = 'UPDATE Programs SET title = :1, description = :2, reward_range = :3, start_date = :4, end_date = :5 WHERE program_id = :6'
    return _execute_query(query, (title, description, reward_range, start_date, end_date, program_id))

def delete_program(program_id):
    query = 'DELETE FROM Programs WHERE program_id = :1'
    return _execute_query(query, (program_id,))

def get_all_programs():
    return _fetch_query('SELECT * FROM Programs')

def create_submission(program_id, hacker_id, vulnerability_type, severity, description, submission_date, status='Pending'):
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Submissions (program_id, hacker_id, vulnerability_type, severity, description, submission_date, status) VALUES (:1, :2, :3, :4, :5, :6, :7) RETURNING submission_id INTO :8', (program_id, hacker_id, vulnerability_type, severity, description, submission_date, status, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_submission error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_submissions_by_program(program_id):
    query = 'SELECT * FROM Submissions WHERE program_id = :1'
    return _fetch_query(query, (program_id,))

def get_submissions_by_hacker(hacker_id):
    query = 'SELECT * FROM Submissions WHERE hacker_id = :1'
    return _fetch_query(query, (hacker_id,))

def update_submission_status(submission_id, new_status):
    conn = create_connection()
    if not conn:
        return False
    try:
        conn.autocommit = False
        cursor = conn.cursor()
        cursor.execute('SELECT hacker_id, status FROM Submissions WHERE submission_id = :1', (submission_id,))
        row = cursor.fetchone()
        if not row:
            return False
        hacker_id, current_status = (row[0], row[1])
        cursor.execute('UPDATE Submissions SET status = :1 WHERE submission_id = :2', (new_status, submission_id))
        if current_status != 'Approved' and new_status == 'Approved':
            cursor.execute('UPDATE Hackers SET reputation_points = reputation_points + 50 WHERE hacker_id = :1', (hacker_id,))
        conn.commit()
        return True
    except oracledb.DatabaseError as e:
        try:
            conn.rollback()
        except Exception:
            pass
        print(f'Transaction failed, rolling back. Error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def delete_submission(submission_id):
    query = 'DELETE FROM Submissions WHERE submission_id = :1'
    return _execute_query(query, (submission_id,))

def create_reward(submission_id, amount, payment_status='Pending', payment_date=None):
    submission = _fetch_query('SELECT status FROM Submissions WHERE submission_id = :1', (submission_id,))
    if not submission:
        print(f'Error: Submission {submission_id} does not exist.')
        return False
    if submission[0]['status'] != 'Approved':
        print(f"Business Logic Error: Cannot create reward. Submission {submission_id} is currently '{submission[0]['status']}'. Must be 'Approved'.")
        return False
    conn = create_connection()
    if not conn:
        return False
    try:
        cursor = conn.cursor()
        out_id = cursor.var(int)
        cursor.execute('INSERT INTO Rewards (submission_id, amount, payment_status, payment_date) VALUES (:1, :2, :3, :4) RETURNING reward_id INTO :5', (submission_id, amount, payment_status, payment_date, out_id))
        conn.commit()
        return out_id.getvalue()[0]
    except oracledb.DatabaseError as e:
        print(f'create_reward error: {e}')
        return False
    finally:
        try:
            cursor.close()
        except Exception:
            pass
        try:
            conn.close()
        except Exception:
            pass

def get_reward_by_submission(submission_id):
    query = 'SELECT * FROM Rewards WHERE submission_id = :1'
    result = _fetch_query(query, (submission_id,))
    return result[0] if result else None

def update_payment_status(reward_id, new_status, payment_date=None):
    query = 'UPDATE Rewards SET payment_status = :1, payment_date = :2 WHERE reward_id = :3'
    return _execute_query(query, (new_status, payment_date, reward_id))
