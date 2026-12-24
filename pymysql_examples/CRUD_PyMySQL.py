import os
import pymysql
from dotenv import load_dotenv
load_dotenv()

def connect():
    return pymysql.connect(host=os.getenv("DB_HOST","127.0.0.1"),
        port=int(os.getenv("DB_PORT","3306")), user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"], database=os.getenv("DB_NAME","student_lookup_demo"),
        charset="utf8mb4", cursorclass=pymysql.cursors.DictCursor, autocommit=False)

def create_student(conn, code, name, dob, gender, class_id):
    with conn.cursor() as cur:
        cur.execute("""INSERT INTO students(student_code,full_name,date_of_birth,gender,class_id,status)
                       VALUES(%s,%s,%s,%s,%s,'active')""",(code,name,dob,gender,class_id))
        return cur.lastrowid

def read_student(conn, code):
    with conn.cursor() as cur:
        cur.execute("""SELECT s.student_code,s.full_name,c.class_name,g.name AS grade_name
                       FROM students s JOIN classes c ON c.id=s.class_id
                       JOIN grades g ON g.id=c.grade_id WHERE s.student_code=%s""",(code,))
        return cur.fetchone()

def update_student(conn, code, name):
    with conn.cursor() as cur:
        cur.execute("UPDATE students SET full_name=%s WHERE student_code=%s",(name,code))
        return cur.rowcount

def delete_student(conn, code):
    with conn.cursor() as cur:
        cur.execute("DELETE FROM students WHERE student_code=%s",(code,))
        return cur.rowcount

if __name__=="__main__":
    conn=connect()
    try:
        create_student(conn,"DEMO1099","Hoc sinh thu nghiem","2010-01-01","Nam",1)
        conn.commit()
        print("READ:",read_student(conn,"DEMO1099"))
        update_student(conn,"DEMO1099","Hoc sinh da cap nhat"); conn.commit()
        print("UPDATED:",read_student(conn,"DEMO1099"))
        delete_student(conn,"DEMO1099"); conn.commit()
        print("Deleted DEMO1099")
    except Exception:
        conn.rollback(); raise
    finally: conn.close()
