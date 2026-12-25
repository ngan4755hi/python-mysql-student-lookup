import os
import hmac
import re

from flask import Flask, request, jsonify
from db import get_db_connection

app = Flask(__name__)


# ==========================================
# 1. TRANG KIEM TRA API
# ==========================================

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Python API da hoat dong!",
        "service": "THPT Nguyen Van Troi",
        "status": "success"
    }), 200


# ==========================================
# 2. KIEM TRA TRANG THAI API VA DATABASE
# ==========================================

@app.route("/api/health", methods=["GET"])
def health():
    connection = None

    try:
        # Tao ket noi den MySQL.
        connection = get_db_connection()

        # Thuc hien truy van nhe de xac nhan database co the phuc vu truy van.
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            cursor.fetchone()

        return jsonify({
            "status": "success",
            "database": "connected",
            "message": "API va MySQL dang hoat dong"
        }), 200

    except Exception:
        # Chi ghi chi tiet loi trong log may chu, khong tra thong tin noi bo ra ngoai.
        app.logger.exception("Database health check failed")

        return jsonify({
            "status": "error",
            "database": "unavailable",
            "message": "Khong the ket noi MySQL"
        }), 503

    finally:
        if connection is not None:
            connection.close()


# ==========================================
# 3. KIEM TRA API KEY
# ==========================================

def check_api_key():
    expected_key = os.environ.get("PYTHON_API_KEY", "")
    provided_key = request.headers.get("X-API-KEY", "")

    # Khong ghi gia tri API Key vao log.
    app.logger.warning(
        "API_KEY_DIAGNOSTIC: configured=%s, received=%s, "
        "expected_length=%s, provided_length=%s",
        bool(expected_key),
        bool(provided_key),
        len(expected_key),
        len(provided_key)
    )

    if not expected_key or not provided_key:
        return False

    # So sanh constant-time de han che rui ro timing attack.
    if not hmac.compare_digest(expected_key, provided_key):
        app.logger.warning("API key validation failed")
        return False

    return True


# ==========================================
# 4. TRA CUU HOC SINH THEO MA CHINH XAC
# ==========================================

@app.route("/api/students/search", methods=["GET"])
def search_students():
    # 1. Kiem tra API Key.
    if not check_api_key():
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    # 2. Nhan ma hoc sinh tu tham so q.
    keyword = request.args.get("q", "").strip()

    if not keyword:
        return jsonify({
            "success": False,
            "message": "Vui long nhap ma hoc sinh"
        }), 400

    # Dong bo quy tac voi PHP va student_code VARCHAR(20):
    # chi chap nhan 3-20 ky tu chu, so, gach ngang va gach duoi.
    if not re.fullmatch(r"[A-Za-z0-9_-]{3,20}", keyword):
        return jsonify({
            "success": False,
            "message": "Ma hoc sinh khong hop le"
        }), 400

    connection = None

    try:
        # 3. Ket noi co so du lieu.
        connection = get_db_connection()

        # 4. Lay thong tin hoc sinh, lop va khoi qua hai quan he JOIN.
        sql = """
            SELECT
                s.id,
                s.student_code,
                s.full_name,
                s.date_of_birth,
                s.gender,
                s.phone,
                s.class_id,
                c.class_name,
                c.grade_id,
                g.name AS grade_name,
                g.code AS grade_code,
                s.status
            FROM students AS s
            LEFT JOIN classes AS c
                ON s.class_id = c.id
            LEFT JOIN grades AS g
                ON c.grade_id = g.id
            WHERE s.status = %s
              AND s.student_code = %s
            LIMIT 1
        """

        # 5. Truyen tham so rieng, khong noi truc tiep keyword vao SQL.
        with connection.cursor() as cursor:
            cursor.execute(sql, ("active", keyword))
            students = cursor.fetchall()

        # 6. Tra ve students dang mang de tuong thich voi PHP hien tai.
        return jsonify({
            "success": True,
            "keyword": keyword,
            "total": len(students),
            "students": students
        }), 200

    except Exception:
        app.logger.exception("Student search failed")

        return jsonify({
            "success": False,
            "message": "Loi khi truy van du lieu"
        }), 500

    finally:
        if connection is not None:
            connection.close()
