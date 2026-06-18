from reportlab.pdfgen import canvas

pdf = canvas.Canvas(
    "EV_Demand_Report.pdf"
)

pdf.drawString(
    100,
    750,
    "Electric Vehicle Charging Demand Report"
)

pdf.drawString(
    100,
    720,
    "Peak charging demand occurs during evening hours."
)

pdf.drawString(
    100,
    700,
    "Weekend demand is higher than weekday demand."
)

pdf.save()

print("Report Generated")