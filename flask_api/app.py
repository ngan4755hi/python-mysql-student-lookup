
import os
import hmac

from flask import Flask, request, jsonify
from db import get_db_connection

app = Flask(__name__)


# ==========================================
# 1. TRANG KIEM TRA API
# ==========================================

@app.route("/")
def home():
    return jsonify({
        "message": "Python API da hoat dong!",
        "service": "THPT Nguyen Van Troi",
        "status": "success"
    })


# ==========================================
# 2. KIEM TRA TRANG THAI DICH VU
# ==========================================

@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "database": "MySQL"
    })


# ==========================================
# 3. KIEM TRA API KEY
# ==========================================

def check_api_key():

    expected_key = os.environ.get("PYTHON_API_KEY", "")
    provided_key = request.headers.get("X-API-KEY", "")

    # Ghi log chan doan, khong ghi gia tri API Key
    app.logger.warning(
        "API_KEY_DIAGNOSTIC: configured=%s, received=%s, expected_length=%s, provided_length=%s",
        bool(expected_key),
        bool(provided_key),
        len(expected_key),
        len(provided_key)
    )

    # Kiem tra Flask co nhan duoc API Key khong
    if not expected_key or not provided_key:
        return False

    # So sanh API Key an toan
    if not hmac.compare_digest(
        expected_key,
        provided_key
    ):
        app.logger.warning("API key validation failed")
        return False

    return True


# ==========================================
# 4. TRA CUU THONG TIN HOC SINH
# ==========================================

@app.route("/api/students/search")
def search_students():

    # Xac thuc API Key
    if not check_api_key():
        return jsonify({
            "success": False,
            "message": "Unauthorized"
        }), 401

    # Lay tu khoa tim kiem
    keyword = request.args.get("q", "").strip()

    # Kiem tra do dai tu khoa
    if len(keyword) < 2:
        return jsonify({
            "success": False,
            "message": "Vui long nhap it nhat 2 ky tu"
        }), 400

    connection = None

    try:
        # Ket noi database
        connection = get_db_connection()

        # Cau lenh SQL co tham so
        sql = """
            SELECT
                s.id,
                s.student_code,
                s.full_name,
                s.date_of_birth,
                s.gender,
                s.phone,
                s.class_id,
                c.class_name
            FROM students AS s
            LEFT JOIN classes AS c
                ON s.class_id = c.id
            WHERE s.status = 'active'
              AND (
                    s.student_code LIKE %s
                    OR s.full_name LIKE %s
              )
            ORDER BY s.full_name ASC
            LIMIT 50
        """

        search_value = f"%{keyword}%"

        # Thuc thi truy van
        with connection.cursor() as cursor:
            cursor.execute(
                sql,
                (search_value, search_value)
            )

            students = cursor.fetchall()

        # Tra ket qua JSON
        return jsonify({
            "success": True,
            "keyword": keyword,
            "total": len(students),
            "students": students
        })

    except Exception:
        app.logger.exception("Student search failed")

        return jsonify({
            "success": False,
            "message": "Loi khi truy van du lieu"
        }), 500

    finally:
        # Dong ket noi database
        if connection:
            connection.close()
