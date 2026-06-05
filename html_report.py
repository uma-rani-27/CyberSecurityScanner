import json

with open("report.json", "r") as file:
    data = json.load(file)

html = f"""
<html>
<head>
<title>CyberSecurity Report</title>
</head>
<body>
<h1>CyberSecurity Scan Report</h1>

<h2>Target</h2>
<p>{data['target']}</p>

<h2>Open Ports</h2>
<ul>
"""

for port in data["open_ports"]:
    html += f"<li>Port {port['port']} - {port['service']}</li>"

html += "</ul><h2>Vulnerabilities</h2><ul>"

for vuln in data["vulnerabilities"]:
    html += f"<li>Port {vuln['port']} - {vuln['warning']}</li>"

html += """
</ul>
</body>
</html>
"""

with open("report.html", "w") as file:
    file.write(html)

print("HTML report created: report.html")