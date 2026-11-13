import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from database.database import get_history


def generate_pdf():
    output_file = Path("output/wifi_audit_report.pdf")
    output_file.parent.mkdir(parents=True, exist_ok=True)

    history = get_history()

    document = SimpleDocTemplate(
        str(output_file),
        pagesize=landscape(A4),
        rightMargin=1.2 * cm,
        leftMargin=1.2 * cm,
        topMargin=1.2 * cm,
        bottomMargin=1.2 * cm,
    )

    styles = getSampleStyleSheet()
    elements = [
        Paragraph("Wi-Fi Security Audit Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(
            "Assessment type: Rule-based Wi-Fi security analysis",
            styles["Normal"],
        ),
        Spacer(1, 16),
    ]

    rows = [[
        "ID", "Network", "Security", "Risk Score",
        "Risk Level", "Audit Timestamp"
    ]]

    for audit_id, ssid, security, score, level, timestamp in history:
        rows.append([
            str(audit_id),
            str(ssid),
            str(security),
            f"{score}/100",
            str(level),
            str(timestamp),
        ])

    if not history:
        elements.append(
            Paragraph("No saved audit results found.", styles["Normal"])
        )
    else:
        table = Table(
            rows,
            repeatRows=1,
            colWidths=[1.2*cm, 4.5*cm, 2.5*cm, 2.5*cm, 2.5*cm, 6.0*cm],
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#243B53")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 6),
        ]))

        elements.append(table)

    elements.append(Spacer(1, 16))
    elements.append(Paragraph(
        "Note: Scores are preliminary estimates based on configured rules. "
        "They do not guarantee the security of a Wi-Fi network.",
        styles["Italic"],
    ))

    document.build(elements)
    print(f"[+] PDF report created: {output_file.resolve()}")


if __name__ == "__main__":
    generate_pdf()
