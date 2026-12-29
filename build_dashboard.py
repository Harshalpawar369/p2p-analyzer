"""Builds dashboard.xlsx: a Data sheet plus a Dashboard driven by Excel formulas."""
import sqlite3
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill

db = sqlite3.connect("p2p.db")
rows = db.execute("""
SELECT i.invoice_id, p.department, i.vendor_id, p.amount, i.amount,
  CAST(julianday(p.approved_date) - julianday(p.created_date) AS INTEGER),
  CAST(pay.paid_date > i.due_date AS INTEGER),
  CASE WHEN ROW_NUMBER() OVER (PARTITION BY i.vendor_id, i.invoice_no, i.amount
       ORDER BY i.invoice_id) > 1 THEN 1 ELSE 0 END
FROM invoices i JOIN purchase_orders p ON p.po_id = i.po_id
JOIN payments pay ON pay.invoice_id = i.invoice_id ORDER BY i.invoice_id
""").fetchall()

wb = Workbook()
dash, data = wb.active, wb.create_sheet("Data")
dash.title = "Dashboard"
data.append(["Invoice", "Department", "Vendor", "PO amount", "Invoice amount",
             "Approval days", "Late", "Duplicate copy", "Mismatch", "Excess billed"])
for n, r in enumerate(rows, start=2):
    data.append(list(r) + [f"=IF(AND(H{n}=0,ABS(E{n}-D{n})>0.01),1,0)", f"=IF(I{n}=1,E{n}-D{n},0)"])
data.freeze_panes = "A2"
data.auto_filter.ref = data.dimensions

last = len(rows) + 1
col = lambda c: f"Data!${c}$2:${c}${last}"
dash["A1"] = "Procure-to-Pay Dashboard (simulated data)"
kpis = [("Invoice entries", f"=COUNTA({col('A')})", "#,##0"),
        ("Duplicate entries", f"=SUM({col('H')})", "#,##0"),
        ("Duplicate value (INR)", f"=SUMIFS({col('E')},{col('H')},1)", "#,##0"),
        ("Amount mismatches", f"=SUM({col('I')})", "#,##0"),
        ("Net excess over PO (INR)", f"=SUM({col('J')})", "#,##0"),
        ("Late payment rate", f"=AVERAGEIFS({col('G')},{col('H')},0)", "0.0%")]
for n, (label, formula, fmt) in enumerate(kpis, start=3):
    dash.cell(n, 1, label)
    dash.cell(n, 2, formula).number_format = fmt

dash.append([])
dash.append(["Department", "Avg approval days", "Late payment rate"])
header = dash.max_row
for d in ["Operations", "IT", "HR", "Marketing", "Finance"]:
    n = dash.max_row + 1
    dash.append([d,
        f"=AVERAGEIFS({col('F')},{col('B')},A{n},{col('H')},0)",
        f"=AVERAGEIFS({col('G')},{col('B')},A{n},{col('H')},0)"])
    dash.cell(n, 2).number_format = "0.0"
    dash.cell(n, 3).number_format = "0.0%"

for ws in (dash, data):
    for row in ws.iter_rows():
        for c in row:
            c.font = Font(name="Arial")
for c in list(data[1]) + list(dash[header]):
    c.font = Font(name="Arial", bold=True, color="FFFFFF")
    c.fill = PatternFill("solid", fgColor="1F4E78")
    c.alignment = Alignment(wrap_text=True)
dash["A1"].font = Font(name="Arial", bold=True, size=16)
dash.column_dimensions["A"].width = 28
dash.column_dimensions["B"].width = 20
dash.column_dimensions["C"].width = 20
for letter in "ABCDEFGHIJ":
    data.column_dimensions[letter].width = 16

for column, title, anchor in [(2, "Average approval days", "E3"), (3, "Late payment rate", "E20")]:
    chart = BarChart()
    chart.title, chart.legend, chart.roundedCorners = title, None, False
    chart.title.overlay = False
    chart.add_data(Reference(dash, min_col=column, min_row=header, max_row=header + 5), titles_from_data=True)
    chart.set_categories(Reference(dash, min_col=1, min_row=header + 1, max_row=header + 5))
    chart.x_axis.delete = chart.y_axis.delete = False
    dash.add_chart(chart, anchor)
wb.save("dashboard.xlsx")
print("Saved dashboard.xlsx")
