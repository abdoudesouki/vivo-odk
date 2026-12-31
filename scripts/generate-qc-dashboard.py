import csv
import html
import shutil
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent

# ODK QC reports
REPORT_DIR = ROOT / "src" / "ontology" / "reports"

# Dashboard output
OUTPUT_DIR = ROOT / "docs" / "qc"
DOWNLOAD_DIR = OUTPUT_DIR / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

def read_tsv(filename):
    path = REPORT_DIR / filename
    if not path.exists():
        return [], []

    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        return reader.fieldnames or [], list(reader)

print("ROOT:", ROOT)
print("REPORT_DIR:", REPORT_DIR)
print("REPORT_DIR exists:", REPORT_DIR.exists())

for filename in [
    "basic-report.tsv",
    "class-count-by-prefix.tsv",
    "edges.tsv",
    "synonyms.tsv",
    "xrefs.tsv",
]:
    headers, rows = read_tsv(filename)
    print(f"\n{filename}")
    print("Headers:", headers)
    print("Rows:", len(rows))
    if rows:
        print("First row:", rows[0])
        
def display_table(filename, title, max_rows=100):
    headers, rows = read_tsv(filename)

    if not headers:
        return f"<h3>{title}</h3><p>Report not available.</p>"

    columns = [
        "<th>" + html.escape(str(h)) + "</th>"
        for h in headers
    ]

    body = []
    for row in rows[:max_rows]:
        cells = [
            "<td>" + html.escape(str(row.get(h, "") or "")) + "</td>"
            for h in headers
        ]
        body.append("<tr>" + "".join(cells) + "</tr>")

    download = (
        f'<a href="reports/{html.escape(filename)}" download>'
        "Download TSV</a>"
    )

    return f"""
    <section>
      <h3>{html.escape(title)}</h3>
      <p>{len(rows)} rows | {download}</p>
      <div class="table-container">
        <table>
          <thead><tr>{''.join(columns)}</tr></thead>
          <tbody>{''.join(body)}</tbody>
        </table>
      </div>
      {f'<p>Showing first {max_rows} rows.</p>' if len(rows) > max_rows else ''}
    </section>
    """


# Read reports
basic_headers, basic_rows = read_tsv("basic-report.tsv")
class_headers, class_rows = read_tsv("class-count-by-prefix.tsv")
edge_headers, edge_rows = read_tsv("edges.tsv")
synonym_headers, synonym_rows = read_tsv("synonyms.tsv")
obsolete_headers, obsolete_rows = read_tsv("obsoletes.tsv")
xref_headers, xref_rows = read_tsv("xrefs.tsv")
# Read ROBOT ontology quality report
robot_report_path = next(
    REPORT_DIR.glob("*-obo-report.tsv"),
    None
)

if robot_report_path:
    robot_headers, robot_rows = read_tsv(robot_report_path.name)
    robot_report_name = robot_report_path.name
else:
    robot_headers, robot_rows = [], []
    robot_report_name = None
# Calculate statistics
def_count = sum(
    1 for row in basic_rows
    if str(row.get("?def", "")).strip()
)

xref_count = sum(
    1 for row in basic_rows
    if str(row.get("?xrefs", "")).strip()
)

class_count = len(basic_rows)
# ROBOT severity statistics
def get_severity(level):
    return sum(
        1 for row in robot_rows
        if str(row.get("Level", "")).strip().upper() == level
    )

error_count = get_severity("ERROR")
warning_count = get_severity("WARN")
info_count = get_severity("INFO")
robot_total = len(robot_rows)
generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

# Copy raw reports
for path in REPORT_DIR.glob("*"):
    if path.is_file():
        shutil.copy2(path, DOWNLOAD_DIR / path.name)

# Include other validation files, if available
validation_files = []
for path in REPORT_DIR.rglob("*"):
    if path.is_file() and path.suffix.lower() not in {".tsv"}:
        validation_files.append(path)

validation_html = ""
if validation_files:
    items = []
    for path in validation_files:
        relative = path.relative_to(REPORT_DIR)
        destination = DOWNLOAD_DIR / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)

        link = "reports/" + relative.as_posix()
        items.append(
            f'<li><a href="{html.escape(link)}">'
            f'{html.escape(relative.as_posix())}</a></li>'
        )

    validation_html = (
        "<section><h2>ROBOT validation reports</h2><ul>"
        + "".join(items)
        + "</ul></section>"
    )
else:
    validation_html = """
    <section>
      <h2>ROBOT validation reports</h2>
      <p>No additional validation report files were found.
      Check the GitHub Actions logs for SPARQL verification results.</p>
    </section>
    """

html_page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VIVO Ontology QC Dashboard</title>
<style>
body {{
    font-family: Arial, sans-serif;
    margin: 0;
    background: #f4f6f9;
    color: #263238;
}}
header {{
    background: #263b55;
    color: white;
    padding: 28px 5%;
}}
main {{
    max-width: 1200px;
    margin: 25px auto;
    padding: 0 20px;
}}
.cards {{
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 16px;
}}
.card, section {{
    background: white;
    padding: 20px;
    margin-bottom: 20px;
    border-radius: 8px;
    box-shadow: 0 2px 6px #00000012;
}}
.card strong {{
    display: block;
    font-size: 30px;
    margin-top: 8px;
}}
.table-container {{
    overflow-x: auto;
}}
table {{
    border-collapse: collapse;
    width: 100%;
    font-size: 13px;
}}
th, td {{
    padding: 9px;
    border: 1px solid #ddd;
    text-align: left;
    overflow-wrap: anywhere;
}}
th {{
    background: #eaf0f6;
}}
tr:nth-child(even) {{
    background: #f8fafc;
}}
a {{
    color: #1769aa;
}}
footer {{
    text-align: center;
    padding: 25px;
    color: #666;
}}
.error-card strong {{
    color: #dc3545;
}}
.card-link {{
    text-decoration: none;
    color: inherit;
    display: block;
}}

html {{
    scroll-behavior: smooth;
}}

[id] {{
    scroll-margin-top: 25px;
}}
</style>
</head>
<body>
<header>
<h1>VIVO Ontology Quality Control</h1>
<p>SPARQL reports and ontology statistics</p>
<p>Generated: {generated}</p>
</header>

<main>
<h2>Overview</h2>
<div class="cards">
  <div class="card">Classes<strong>{class_count}</strong></div>
  <div class="card">Classes with definitions<strong>{def_count}</strong></div>
  <div class="card">Classes with xrefs<strong>{xref_count}</strong></div>
  <div class="card">Ontology relationships<strong>{len(edge_rows)}</strong></div>
  <div class="card">Synonym rows<strong>{len(synonym_rows)}</strong></div>
  <div class="card">Obsolete rows<strong>{len(obsolete_rows)}</strong></div>
  <a href="#robot-report" class="card-link">
    <div class="card error-card">
        ROBOT Errors
        <strong>{error_count}</strong>
    </div>
</a>

<div class="card">
    ROBOT Warnings
    <strong>{warning_count}</strong>
</div>

<div class="card">
    ROBOT Information
    <strong>{info_count}</strong>
</div>

<div class="card">
    Total ROBOT Findings
    <strong>{robot_total}</strong>
</div>
</div>
<h2>SPARQL reports</h2>

<div id="class-count"></div>
{display_table("class-count-by-prefix.tsv", "Class count by prefix")}

<div id="basic-report"></div>
{display_table("basic-report.tsv", "Basic ontology report")}

<div id="edges-report"></div>
{display_table("edges.tsv", "Ontology relationships", 100)}

<div id="synonyms-report"></div>
{display_table("synonyms.tsv", "Synonyms", 100)}

<div id="obsoletes-report"></div>
{display_table("obsoletes.tsv", "Obsolete entities")}

<div id="xrefs-report"></div>
{display_table("xrefs.tsv", "Cross-references")}

<div id="robot-report"></div>
{display_table(robot_report_name, "ROBOT Ontology Quality Report", 200)
 if robot_report_name else
 "<section><h3>ROBOT Ontology Quality Report</h3>"
 "<p>ROBOT report not available.</p></section>"}
 
{validation_html}

</main>
<footer>VIVO Ontology | Generated automatically from ODK SPARQL reports</footer>
</body>
</html>
"""

(OUTPUT_DIR / "index.html").write_text(html_page, encoding="utf-8")

print(f"Dashboard generated: {OUTPUT_DIR / 'index.html'}")
print(f"Reports copied to: {DOWNLOAD_DIR}")
