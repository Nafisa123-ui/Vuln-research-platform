def generate(vuln):
    return {
        "Title": vuln[1],
        "Description": vuln[2],
        "Severity": vuln[3],
        "PoC": vuln[5],
        "Remediation": vuln[6]
    }

