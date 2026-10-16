from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, Spacer, TableStyle


def alternating_colors():
    path = Path(__file__)
    output_dir = path.parent / "output"
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / f"{path.stem}.pdf"

    doc = SimpleDocTemplate(str(output_path), pagesize=letter)
    story = []

    data = [
        [f"COLUMN {x}" for x in range(1, 6)],
        [x for x in range(1, 6)],
        ["a", "b", "c", "d", "e"],
        ["F", "G", "H", "I", "J"],
    ]
    table_style = TableStyle(
        [
            ("GRID", (0, 0), (-1, -1), 0.5, colors.gray),
            ("BACKGROUND", (0, 0), (-1, 0), colors.cadetblue),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.whitesmoke]),
        ]
    )

    table = Table(data)
    table.setStyle(table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    alternating_colors()
