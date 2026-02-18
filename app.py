from flask import Flask, render_template, request, redirect
from modules import db, risk_engine, report_engine 
from modules import cvss_engine
import modules.pdf_generator as pdf_gen
from flask import send_file


app = Flask(__name__)

@app.route("/")
def dashboard():
    vulns = db.get_all()
    total = len(vulns)
    critical = len([v for v in vulns if v[3]=="Critical"])
    return render_template("dashboard.html", data=vulns,
                           total=total, critical=critical)

@app.route("/submit", methods=["GET","POST"])
def submit():
    if request.method=="POST":

        # CVSS Inputs
        av = request.form["av"]
        ac = request.form["ac"]
        pr = request.form["pr"]
        ui = request.form["ui"]
        impact_metric = request.form["impact_metric"]

        score = cvss_engine.calculate_cvss(av, ac, pr, ui, impact_metric)
        severity = cvss_engine.severity_from_score(score)

        data = (
            request.form["title"],
            request.form["description"], 
            request.form["methodology"],
            score,
            severity,
            request.form["impact"],
            request.form["poc"],
            request.form["remediation"]
        )

        db.insert(data)
        return redirect("/")

    return render_template("submit.html")

@app.route("/report/<int:id>")
def report(id):
    vuln = db.get_one(id)
    report = report_engine.generate(vuln)
    risk = risk_engine.classify(vuln[3])
    return render_template("report.html", vuln=vuln,
                           report=report, risk=risk)

@app.route("/export/<int:id>")
def export_pdf(id):
    vuln = db.get_one(id)
    file_path = pdf_gen.generate_pdf(vuln)
    return send_file(file_path, as_attachment=True)


app.run(debug=True)