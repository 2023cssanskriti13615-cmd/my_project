from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference

def run_excel_bot():

    # Create Workbook
    wb = Workbook()

    # Select Sheet
    ws = wb.active

    ws.title = "Sales Report"

    # Add Heading
    ws.append(["Month", "Sales"])

    # Sample Data
    data = [
        ["January", 5000],
        ["February", 7000],
        ["March", 6500],
        ["April", 9000],
        ["May", 8500]
    ]

    # Insert Data
    for row in data:
        ws.append(row)

    # Create Chart
    chart = BarChart()

    chart.title = "Monthly Sales"

    data_ref = Reference(
        ws,
        min_col=2,
        min_row=1,
        max_row=6
    )

    category_ref = Reference(
        ws,
        min_col=1,
        min_row=2,
        max_row=6
    )

    chart.add_data(data_ref, titles_from_data=True)

    chart.set_categories(category_ref)

    # Add chart to sheet
    ws.add_chart(chart, "D2")

    # Save File
    wb.save("reports/sales_report.xlsx")