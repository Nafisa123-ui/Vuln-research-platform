from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.platypus import Table
from reportlab.lib.units import inch

def generate_pdf(vuln):
    file_path = f"report_{vuln[0]}.pdf"
    doc = SimpleDocTemplate(file_path)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("Vulnerability Research Report", styles['Title']))
    elements.append(Spacer(1, 0.3 * inch))

    data = [
        ["Title", vuln[1]],
        ["CVSS Score", str(vuln[4])],
        ["Severity", vuln[5]],
        ["Description", vuln[2]],
        ["PoC", vuln[7]],
        ["Remediation", vuln[8]]
    ]

    table = Table(data, colWidths=[1.5*inch, 4*inch])
    table.setStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.grey),
        ('GRID', (0,0), (-1,-1), 0.5, colors.black)
    ])

    elements.append(table)
    doc.build(elements)

    return file_path

