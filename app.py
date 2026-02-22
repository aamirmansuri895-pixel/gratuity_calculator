from flask import Flask, render_template, request, send_file
from reportlab.pdfgen import canvas
import io
import datetime

# Step 1: Create the Flask app
app = Flask(__name__)

# Step 2: Home route (form)
@app.route("/")
def index():
    return render_template("form.html")

# Step 3: Calculation route
@app.route("/calculate", methods=["POST"])
def calculate():
    # Collect form data
    emp_no = request.form["emp_no"]
    name = request.form["name"]
    designation = request.form["designation"]
    scale = request.form["scale"]
    department = request.form["department"]
    location = request.form["location"]
    dob = request.form["dob"]
    doj = request.form["doj"]
    dol = request.form["dol"]
    reason = request.form["reason"]
    basic = float(request.form["basic"])
    da = float(request.form["da"])

    # Auto calculations
    total = basic + da
    fifteen_days_wages = (total / 26) * 15

    # Years of service
    doj_date = datetime.datetime.strptime(doj, "%Y-%m-%d")
    dol_date = datetime.datetime.strptime(dol, "%Y-%m-%d")
    years = (dol_date - doj_date).days // 365

    # Gratuity formula
    gratuity = fifteen_days_wages * years

    # PDF generation
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 820, f"Employee No.: {emp_no}")
    p.drawString(100, 800, f"Name: {name}")
    p.drawString(100, 780, f"Designation: {designation}")
    p.drawString(100, 760, f"Scale: {scale}")
    p.drawString(100, 740, f"Department: {department}")
    p.drawString(100, 720, f"Location: {location}")
    p.drawString(100, 700, f"DOB: {dob}")
    p.drawString(100, 680, f"DOJ: {doj}")
    p.drawString(100, 660, f"DOL: {dol}")
    p.drawString(100, 640, f"Reason for Leaving: {reason}")
    p.drawString(100, 620, f"Basic Salary: {basic}")
    p.drawString(100, 600, f"DA: {da}")
    p.drawString(100, 580, f"Total (Basic + DA): {total}")
    p.drawString(100, 560, f"15 Days Wages: {fifteen_days_wages:.2f}")
    p.drawString(100, 540, f"Years of Service: {years}")
    p.drawString(100, 520, f"Gratuity: {gratuity:.2f}")
    p.save()

    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="gratuity_report.pdf", mimetype="application/pdf")

# Step 4: Run the app
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)



