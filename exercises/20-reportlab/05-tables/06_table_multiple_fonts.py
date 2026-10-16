from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle


def multiple_table_fonts():
    path = Path(__file__)
    output_dir = path.parent / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"{path.stem}.pdf"

    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []

    data = [
        [f"col_{x}" for x in range(1, 6)],
        [x for x in range(1, 6)],
        ["a", "b", "c", "d", "e"],
    ]

    table_style = TableStyle(
        [
            ("FONT", (0, 0), (-1, 0), "Times-Roman"),
            ("FONT", (0, 1), (-1, 1), "Helvetica", 24),
            ("FONT", (0, 2), (-1, 2), "Courier", 12),
        ]
    )

    table = Table(data)
    table.setStyle(table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    multiple_table_fonts()
