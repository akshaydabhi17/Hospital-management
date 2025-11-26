from flask import Flask,render_template,request,redirect,url_for,flash,session
from flask_mysqldb import MySQL
import MySQLdb.cursors
import re

app = Flask(__name__)



app.secret_key="Dabhi@ak"

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'hospital'

mysql = MySQL(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/department")
def department():
    return render_template("department.html")

@app.route("/doctor")
def doctor():
    return render_template("doctor.html")

@app.route("/contact",methods=['POST','GET'])
def contact():
     if not session.get("loggedin"):
        flash("You must login first to contact!", "warning")
        return redirect(url_for("login"))

     if request.method == 'POST':
         name = request.form['name']
         email = request.form['email']
         phone = request.form['phone']
         message = request.form['message']
         cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
         cursor.execute("INSERT INTO contact (name,email,phone,message) VALUES (%s,%s,%s,%s)",(name,email,phone,message))
         mysql.connection.commit()
         mysql.connection.close()
         return redirect("/contact")

     return render_template("contact.html")

@app.route("/appointment", methods=["GET", "POST"])
def appointment():
    doctor_data = {
    "general": ["Dr. Mehta", "Dr. Sharma"],
    "cardiology": ["Dr. Patel", "Dr. Verma"],
    "neurology": ["Dr. Nair", "Dr. Kapoor"],
    "orthopedics": ["Dr. Singh", "Dr. Gupta"],
    "pediatrics": ["Dr. Iyer", "Dr. Khan"],
    "dermatology": ["Dr. Bose", "Dr. Das"]
}
    departments = list(doctor_data.keys())
    if not session.get("loggedin"):
        flash("Please login first to book an appointment", "warning")
        return redirect(url_for("login"))
    if request.method == "POST":
        patientName = request.form["patientName"]
        patientEmail = request.form["patientEmail"]
        patientPhone = request.form["patientPhone"]
        department = request.form["department"]
        doctor_data = request.form["doctor"]
        appointmentDate = request.form["appointmentDate"]
        appointmentTime = request.form["appointmentTime"]
        notes = request.form.get("notes")

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute("INSERT INTO appointment(patientName, patientEmail, patientPhone, department,doctor_data, appointmentDate, appointmentTime, notes) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)", (patientName, patientEmail, patientPhone, department,doctor_data,appointmentDate, appointmentTime, notes))
        mysql.connection.commit()
        cursor.close()

        flash("Appointment successfully created!", "success")
        return redirect(url_for("appointment"))

    return render_template("appointment.html", departments=departments, doctor_data=doctor_data)

@app.route("/login",methods=['GET','POST'])
def login():  
    if request.method == 'POST':
        email = request.form['email']
        password = request.form.get('password')

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute("SELECT * FROM register WHERE email=%s AND password=%s",(email,password))
        account = cursor.fetchone()

        if account:
            session['loggedin'] = True
            session['userid'] = account['userid']
            session['name'] = account['name']
            session['email'] = account['email']
            flash("Login successfull!","success")
            return redirect("/")
        else:
            flash("Incorrect Email/Password!","danger")
    return render_template("login.html")

@app.route("/register",methods=['GET','POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        # check if email already exists
        cursor.execute("SELECT * FROM register WHERE email = %s",(email,))
        account = cursor.fetchone()
        if account:
            flash("Email already exists !","danger")
        elif not re.match(r'[^@]+@[^@]+\.[^@]+', email):
            flash("Invalid email address !","danger")
        elif not name or not password:
            flash("Please fill out the form!","danger")
        else:
            cursor.execute("INSERT INTO register(name,email,password) VALUES(%s,%s,%s)",(name,email,password))
            mysql.connection.commit()
            flash("You have successfully registered!","success")
            return redirect("/register")    
    return render_template("register.html")

@app.route('/logout')
def logout():
    session.clear()
    flash("Are You Sure logout in this website ? ", "logout")
    return redirect(url_for('login'))


@app.route("/adlogin", methods=['GET', 'POST'])
def adlogin():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        cursor = mysql.connection.cursor(MySQLdb.cursors.DictCursor)
        cursor.execute("SELECT * FROM adlogin WHERE email=%s AND password=%s", (email, password))
        user = cursor.fetchone()

        if user:  # if record found
            session['admin_loggedin'] = True
            session['admin_email'] = user['email']
            flash("Login successful!", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid Email or Password", "danger")
            return redirect(url_for('adlogin'))

    return render_template("adlogin.html")

@app.route("/dashboard")
def dashboard():
    if 'admin_loggedin' in session:
        cur = mysql.connection.cursor()

        cur.execute("SELECT * FROM register")
        users_data = cur.fetchall()
        cur.execute("SELECT COUNT(*) FROM register")
        total_user = cur.fetchone()[0]
        cur.execute("SELECT * FROM contact")
        contact_data = cur.fetchall()
        cur.execute("SELECT COUNT(*) FROM contact")
        total_contact = cur.fetchone()[0]
        cur.execute("SELECT * FROM appointment")
        appointment_data = cur.fetchall()
        cur.execute("SELECT COUNT(*) FROM appointment")
        total_appointment = cur.fetchone()[0]
        cur.close()
        return render_template("dashboard.html",users=users_data, contact=contact_data, appointments = appointment_data,total_appointment=total_appointment,total_contact=total_contact,total_user=total_user,email=session['admin_email'])
    else:
        flash("Please login first", "warning")
        return redirect(url_for('adlogin'))  
    


@app.route('/contact_delete/<int:id>')
def contact_delete(id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM contact WHERE id = %s", (id,))
    mysql.connection.commit()
    flash("Record deleted successfully!", "success")
    return redirect(url_for('dashboard'))

@app.route('/login_delete/<int:id>')
def login_delete(id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM register WHERE userid = %s", (id,))
    mysql.connection.commit()
    flash("Record deleted successfully!", "success")
    return redirect(url_for('dashboard'))

@app.route('/appointment_delete/<int:id>')
def appointment_delete(id):
    cursor = mysql.connection.cursor()
    cursor.execute("DELETE FROM appointment WHERE id = %s", (id,))
    mysql.connection.commit()
    flash("Record deleted successfully!", "success")
    return redirect(url_for('dashboard'))


@app.route("/update_appointment/<int:id>", methods=["GET", "POST"])
def update_appointment(id):
    cur = mysql.connection.cursor()

    if request.method == 'POST':
        name = request.form['patientName']
        email = request.form['patientEmail']
        phone = request.form['patientPhone']
        department = request.form['department']
        doctor = request.form['doctor_data']
        date = request.form['appointmentDate']
        time = request.form['appointmentTime']

        cur.execute("""
            UPDATE appointment 
            SET patientName=%s, patientEmail=%s, patientPhone=%s, department=%s, doctor_data=%s, appointmentDate=%s, appointmentTime=%s 
            WHERE id=%s
        """, (name, email, phone, department, doctor, date, time, id))
        mysql.connection.commit()
        flash("Record Updated Successfully!")
        return redirect(url_for('dashboard'))

    cur.execute("SELECT * FROM appointment WHERE id=%s", [id])
    appointment = cur.fetchone()
    cur.close()
    return render_template('update_appointment.html', appointment=appointment)
    

@app.route("/adlogout")
def adlogout():
    session.pop('admin_loggedin', None)
    session.pop('admin_email', None)
    flash("You have logged out successfully", "info")
    return redirect(url_for('adlogin'))

app.run(debug=True)
