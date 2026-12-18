# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV to JSON, XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

CSV_FILE = "students.csv"
JSON_FILE = "cleaned_students.json"
XML_FILE = "cleaned_students.xml"
HTML_FILE = "student_report.html"

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["101", "Aarav", "AIML", "88", "Pass"],
    ["102", "Mira", "CSE", "76", "Pass"],
    ["103", "Rohan", "AIML", "91", "Pass"],
    ["104", "Diya", "ECE", "65", "Pass"],
    ["105", "Kabir", "CSE", "42", "Fail"],
    ["106", "Anaya", "AIML", "82", "Pass"],
    ["107", "Ishaan", "ECE", "55", "Pass"],
    ["108", "Sara", "CSE", "95", "Pass"],
    ["109", "Vivaan", "AIML", "38", "Fail"],
    ["110", "Tara", "ECE", "73", "Pass"]
]

def create_csv():
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        csv.writer(file).writerows(SAMPLE_ROWS)

def run_etl(threshold=60):
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    for row in records:
        row["Score"] = float(row["Score"])

    scores = [row["Score"] for row in records]
    grouped = {}
    for row in records:
        grouped.setdefault(row["Branch"], []).append(row["Score"])

    print("--- SUMMARY STATISTICS ---")
    print(f"Overall count: {len(scores)}")
    print(f"Mean: {statistics.mean(scores):.2f}")
    print(f"Minimum: {min(scores):.2f}")
    print(f"Maximum: {max(scores):.2f}")
    for branch, values in grouped.items():
        print(f"{branch}: count={len(values)}, mean={statistics.mean(values):.2f}, "
              f"min={min(values):.2f}, max={max(values):.2f}")

    filtered = [row for row in records if row["Score"] >= threshold]

    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(filtered, file, indent=4)

    root = ET.Element("Students")
    for row in filtered:
        student = ET.SubElement(root, "Student")
        for key, value in row.items():
            ET.SubElement(student, key).text = str(value)
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(XML_FILE, encoding="utf-8", xml_declaration=True)

    headers = ["ID", "Name", "Branch", "Score", "Status"]
    html = [
        "<!DOCTYPE html><html><head><meta charset='UTF-8'>",
        "<title>Student ETL Report</title>",
        "<style>body{font-family:Arial;margin:30px;background:#f4f6fa}"
        "table{border-collapse:collapse;background:white;width:100%}"
        "th,td{padding:10px;border:1px solid #ccc;text-align:left}"
        "th{background:#243b5a;color:white}</style></head><body>",
        "<h1>Filtered Student Report</h1>",
        f"<p>Students with score at least {threshold}</p><table><tr>",
        "".join(f"<th>{h}</th>" for h in headers), "</tr>"
    ]
    for row in filtered:
        html.append("<tr>" + "".join(f"<td>{escape(str(row[h]))}</td>" for h in headers) + "</tr>")
    html.append("</table></body></html>")
    Path(HTML_FILE).write_text("\n".join(html), encoding="utf-8")

    print(f"\nFiltered records (score >= {threshold}): {len(filtered)}")
    print(f"Created: {JSON_FILE}, {XML_FILE}, {HTML_FILE}")

if __name__ == "__main__":
    create_csv()
    run_etl()
