from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Image


def table_paragraph():
    path = Path(__file__)
    output_dir = path.parent / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"{path.stem}.pdf"
    image_path = path.parent.parent / "assets" / "python.png"

    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []
    p = Paragraph("This is some <font color=blue size=14>formatted</font> text.")
    image = Image(str(image_path), 50, 50)

    data = [
        [f"col_{x}" for x in range(1, 6)],
        [p for _ in range(1, 6)],
        ["a", "b", "c", "d", "e"],
        [image for _ in range(1, 6)],
    ]

    table_style = TableStyle([("GRID", (0, 0), (-1, -1), 0.25, colors.black)])

    table = Table(data, style=table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    table_paragraph()
