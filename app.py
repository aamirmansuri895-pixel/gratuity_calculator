from flask import Flask, render_template, request, send_file
from reportlab.pdfgen import canvas
import io
import datetime

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("form.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    # Get form data
    name = request.form["name"]
    doj = request.form["doj"]
    dor = request.form["dor"]
    salary = float(request.form["salary"])

    # Calculate years of service
    doj_date = datetime.datetime.strptime(doj, "%Y-%m-%d")
    dor_date = datetime.datetime.strptime(dor, "%Y-%m-%d")
    years = (dor_date - doj_date).days // 365

    # Gratuity formula (basic example)
    gratuity = (salary * 15 * years) / 26

    # Generate PDF
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 750, f"Employee: {name}")
    p.drawString(100, 730, f"Years of Service: {years}")
    p.drawString(100, 710, f"Gratuity: {gratuity:.2f}")
    p.save()

    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name="gratuity_report.pdf", mimetype="application/pdf")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)


