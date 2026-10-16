from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Spacer


def table_grids():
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
            ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.red),
            ("BOX", (0, 0), (-1, -1), 0.25, colors.black),
        ]
    )

    table = Table(data)
    table.setStyle(table_style)
    story.append(table)

    story.append(Spacer(0, 25))

    table = Table(data, style=[("GRID", (0, 0), (-1, -1), 0.5, colors.blue)])
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    table_grids()
