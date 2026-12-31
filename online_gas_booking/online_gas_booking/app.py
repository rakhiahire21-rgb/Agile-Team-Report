# from flask import Flask, render_template, request, redirect, url_for, session
# import mysql.connector

# app = Flask(__name__)
# app.secret_key = "mysecretkey"

# # ---------- DATABASE ----------
# def get_db():
#     conn = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="tanu_deore1234"
#         database="gas_booking"
#     )
#     return conn

# # ---------- CREATE TABLES ----------
# conn = get_db()
# conn.execute("""
# CREATE TABLE IF NOT EXISTS users (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     name TEXT,
#     mobile TEXT,
#     password TEXT,
#     customer_no TEXT
# )
# """)

# conn.execute("""
# CREATE TABLE IF NOT EXISTS bookings (
#     id INTEGER PRIMARY KEY AUTOINCREMENT,
#     user_id INTEGER,
#     cname TEXT,
#     consumer TEXT,
#     mobile TEXT,
#     address TEXT,
#     status TEXT,
#     booking_date TEXT,
#     gas_brand TEXT
# )
# """)
# conn.commit()
# conn.close()

# # ---------- INDEX ----------
# @app.route("/")
# def index():
#     return render_template("index.html")

# # ---------- REGISTER ----------
# @app.route("/register", methods=["GET", "POST"])
# def register():
#     if request.method == "POST":
#         name = request.form["name"]
#         mobile = request.form["mobile"]
#         password = request.form["password"]
#         customer_no = request.form.get("customer_no")

#         conn = get_db()
#         conn.execute(
#             "INSERT INTO users (name, mobile, password, customer_no) VALUES (?, ?, ?, ?)",
#             (name, mobile, password, customer_no)
#         )
#         conn.commit()
#         conn.close()

#         return redirect(url_for("login"))

#     return render_template("register.html")


# #---------------about----------------
# @app.route("/about")
# def about():
#     return render_template("about.html")


# # ---------- USER LOGIN ----------
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     error = None
#     if request.method == "POST":
#         mobile = request.form["mobile"]
#         password = request.form["password"]
#         customer_no = request.form.get("customer_no")
        

#         conn = get_db()
#         user = conn.execute(
#             "SELECT * FROM users WHERE mobile=? AND password=? AND customer_no=? ",
#             (mobile, password, customer_no)
#         ).fetchone()
#         conn.close()

#         if user:
#             session['user_id'] = user['id']
#             session['user_name'] = user['name']
#             return redirect(url_for("gas_booking"))
#         else:
#             error = "Invalid Login"

#     return render_template("login.html", error=error)

# # ---------- GAS BOOKING ----------
# @app.route("/gas_booking")
# def gas_booking():
#     if 'user_id' not in session:
#         return redirect(url_for("login"))
#     return render_template("gas_booking.html")


# @app.route("/book", methods=["POST"])
# def book():
#     if "user_id" not in session:
#         return redirect(url_for("login"))

#     cname = request.form["cname"]
#     consumer = request.form["consumer"]
#     mobile = request.form["mobile"]
#     address = request.form["address"]
#     gas_brand= request.form["gas_brand"]

#     conn = get_db()

#     # 🔎 Login केलेल्या user ची माहिती
#     user = conn.execute(
#         "SELECT * FROM users WHERE id=?",
#         (session["user_id"],)
#     ).fetchone()

#     from datetime import datetime
#     date = datetime.now().strftime("%d-%m-%Y")

#     # conn.execute("""
#     # INSERT INTO bookings 
#     # (user_id, cname, consumer, mobile, address, gas_brand, booking_date, status)
#     # VALUES (?, ?, ?, ?, ?, ?, ?, ?)
#     #  """, (session["user_id"], cname, consumer, mobile, address, gas_brand, date, "Pending"))



#     # ❌ Invalid information logic
#     if user is None or user["mobile"] != mobile or user["customer_no"] != consumer:
#         conn.close()
#         return render_template(
#             "gas_booking.html",
#             error="Invalid information! Please check Mobile or Consumer Number"
#         )

#     # ✅ Correct info → booking insert
#     conn.execute(
#         "INSERT INTO bookings (user_id, cname, consumer, mobile, address,gas_brand,booking_date, status) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
#         (session["user_id"], cname, consumer, mobile, address, gas_brand, date, "Pending")
#     )


#     conn.commit()
#     conn.close()

#     return redirect(url_for("status"))


# # ---------- STATUS ----------
# @app.route("/status")
# def status():
#     if 'user_id' not in session:
#         return redirect(url_for("login"))

#     conn = get_db()
#     # bookings = conn.execute("SELECT * FROM bookings ").fetchall()
#     bookings= conn.execute("SELECT * FROM bookings WHERE user_id=?",(session["user_id"],)).fetchall()
#     conn.close()

#     return render_template("status.html", bookings=bookings)

# # ---------- ADMIN LOGIN ----------
# @app.route("/admin", methods=["GET", "POST"])
# def admin():
#     error = None
#     if request.method == "POST":
#         if request.form["username"] == "admin" and request.form["password"] == "admin123":
#             session['admin'] = True
#             return redirect(url_for("admin_dashboard"))
#         else:
#             error = "Invalid Admin Login"

#     return render_template("admin.html", error=error)

# # ---------- ADMIN DASHBOARD ----------
# @app.route("/admin_dashboard")
# def admin_dashboard():
#     if 'admin' not in session:
#         return redirect(url_for("admin"))

#     conn = get_db()
#     bookings = conn.execute("SELECT * FROM bookings").fetchall()
#     conn.close()

#     return render_template("admin_dashboard.html", bookings=bookings)

# # ---------- APPROVE ----------
# @app.route("/approve/<int:id>")
# def approve(id):
#     if 'admin' not in session:
#         return redirect(url_for("admin"))

#     conn = get_db()
#     conn.execute("UPDATE bookings SET status='Approved' WHERE id=?", (id,))
#     conn.commit()
#     conn.close()

#     return redirect(url_for("admin_dashboard"))

# # ---------- REJECT ----------
# @app.route("/reject/<int:id>")
# def reject(id):
#     if 'admin' not in session:
#         return redirect(url_for("admin"))

#     conn = get_db()
#     conn.execute("UPDATE bookings SET status='Rejected' WHERE id=?", (id,))
#     conn.commit()
#     conn.close()

#     return redirect(url_for("admin_dashboard"))

# # ---------- ADMIN LOGOUT ----------
# @app.route("/admin_logout")
# def admin_logout():
#     session.pop('admin', None)
#     return redirect(url_for("admin"))

# # ---------- RUN ----------
# if __name__ == "__main__":
#     app.run(debug=True)




from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from datetime import datetime

app = Flask(__name__)
app.secret_key = "mysecretkey"


# ---------- DATABASE ----------
def get_db():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="tanu_deore1234",
        database="gas_booking"
    )
    return conn


# ---------- INDEX ----------
@app.route("/")
def index():
    return render_template("index.html")


# ---------- REGISTER ----------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        mobile = request.form["mobile"]
        password = request.form["password"]
        customer_no = request.form.get("customer_no")

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO users (name, mobile, password, customer_no)
            VALUES (%s, %s, %s, %s)
            """,
            (name, mobile, password, customer_no)
        )

        conn.commit()
        cursor.close()
        conn.close()

        return redirect(url_for("login"))

    return render_template("register.html")


# ---------- ABOUT ----------
@app.route("/about")
def about():
    return render_template("about.html")


# ---------- USER LOGIN ----------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        mobile = request.form["mobile"]
        password = request.form["password"]
        customer_no = request.form.get("customer_no")

        conn = None
        cursor = None

        try:
            conn = get_db()
            cursor = conn.cursor(dictionary=True, buffered=True)

            cursor.execute(
                """
                SELECT id, name
                FROM users
                WHERE mobile=%s
                  AND password=%s
                  AND customer_no=%s
                """,
                (mobile, password, customer_no)
            )

            user = cursor.fetchone()

            if user:
                session["user_id"] = user["id"]
                session["user_name"] = user["name"]

                return redirect(url_for("gas_booking"))

            error = "Invalid Login"

        except mysql.connector.Error as e:
            print("Database Error:", e)
            error = "Database error. Please check the server."

        finally:
            if cursor is not None:
                cursor.close()
            if conn is not None and conn.is_connected():
                conn.close()

    return render_template("login.html", error=error)






# # ---------- USER LOGIN ----------
# @app.route("/login", methods=["GET", "POST"])
# def login():
#     error = None

#     if request.method == "POST":
#         mobile = request.form["mobile"]
#         password = request.form["password"]
#         customer_no = request.form.get("customer_no")

#         conn = get_db()
#         cursor = conn.cursor(dictionary=True)

#         cursor.execute(
#             """
#             SELECT * FROM users
#             WHERE mobile=%s AND password=%s AND customer_no=%s
#             """,
#             (mobile, password, customer_no)
#         )

#         user = cursor.fetchone()

#         cursor.close()
#         conn.close()

#         if user:
#             session["user_id"] = user["id"]
#             session["user_name"] = user["name"]

#             return redirect(url_for("gas_booking"))

#         else:
#             error = "Invalid Login"

#     return render_template("login.html", error=error)


# # ---------- GAS BOOKING ----------
# @app.route("/gas_booking")
# def gas_booking():
#     if "user_id" not in session:
#         return redirect(url_for("login"))

#     return render_template("gas_booking.html")


# ---------- BOOK GAS ----------
@app.route("/book", methods=["POST"])
def book():

    if "user_id" not in session:
        return redirect(url_for("login"))

    cname = request.form["cname"]
    consumer = request.form["consumer"]
    mobile = request.form["mobile"]
    address = request.form["address"]
    gas_brand = request.form["gas_brand"]

    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    # Login केलेल्या user ची माहिती
    cursor.execute(
        "SELECT * FROM users WHERE id=%s",
        (session["user_id"],)
    )

    user = cursor.fetchone()

    date = datetime.now().strftime("%d-%m-%Y")

    # Invalid information
    if user is None or user["mobile"] != mobile or user["customer_no"] != consumer:

        cursor.close()
        conn.close()

        return render_template(
            "gas_booking.html",
            error="Invalid information! Please check Mobile or Consumer Number"
        )

    # Correct information → booking insert
    cursor.execute(
        """
        INSERT INTO bookings
        (user_id, cname, consumer, mobile, address,
         gas_brand, booking_date, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """,
        (
            session["user_id"],
            cname,
            consumer,
            mobile,
            address,
            gas_brand,
            date,
            "Pending"
        )
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("status"))


# ---------- STATUS ----------
@app.route("/status")
def status():

    if "user_id" not in session:
        return redirect(url_for("login"))

    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM bookings WHERE user_id=%s",
        (session["user_id"],)
    )

    bookings = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "status.html",
        bookings=bookings
    )


# ---------- ADMIN LOGIN ----------
@app.route("/admin", methods=["GET", "POST"])
def admin():

    error = None

    if request.method == "POST":

        if (
            request.form["username"] == "admin"
            and request.form["password"] == "admin123"
        ):
            session["admin"] = True

            return redirect(url_for("admin_dashboard"))

        else:
            error = "Invalid Admin Login"

    return render_template(
        "admin.html",
        error=error
    )


# ---------- ADMIN DASHBOARD ----------
@app.route("/admin_dashboard")
def admin_dashboard():

    if "admin" not in session:
        return redirect(url_for("admin"))

    conn = get_db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM bookings")

    bookings = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "admin_dashboard.html",
        bookings=bookings
    )


# ---------- APPROVE ----------
@app.route("/approve/<int:id>")
def approve(id):

    if "admin" not in session:
        return redirect(url_for("admin"))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE bookings SET status=%s WHERE id=%s",
        ("Approved", id)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("admin_dashboard"))


# ---------- REJECT ----------
@app.route("/reject/<int:id>")
def reject(id):

    if "admin" not in session:
        return redirect(url_for("admin"))

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE bookings SET status=%s WHERE id=%s",
        ("Rejected", id)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for("admin_dashboard"))


# ---------- ADMIN LOGOUT ----------
@app.route("/admin_logout")
def admin_logout():

    session.pop("admin", None)

    return redirect(url_for("admin"))


# ---------- RUN ----------
if __name__ == "__main__":
    app.run(debug=True)