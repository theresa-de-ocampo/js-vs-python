from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle


def table_cell_lines():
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
        ["F", "G", "H", "I", "J"],
    ]

    table_style = TableStyle(
        [
            ("LINEABOVE", (0, 0), (-1, 0), 0.5, colors.red),
            ("LINEBELOW", (0, 0), (-1, 0), 1.5, colors.blue),
            ("LINEBEFORE", (0, 0), (0, -1), 2.5, colors.orange),
            ("LINEAFTER", (-1, 0), (-1, -1), 3.5, colors.green),
        ]
    )

    table = Table(data)
    table.setStyle(table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    table_cell_lines()
