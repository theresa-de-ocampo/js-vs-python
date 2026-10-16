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
        ["ROW 1", "a", "b", "c", "d", "e"],
        ["ROW 2", "F", "G", "H", "I", "J"],
        ["ROW 3", "k", "l", "m", "n", "o"],
        ["ROW 4", "P", "Q", "R", "S", "T"],
    ]
    table_style = TableStyle(
        [
            (
                "ROWBACKGROUNDS",
                (1, 0),
                (-1, -1),
                [colors.red, colors.white, colors.blue],
            ),
        ]
    )

    table = Table(data)
    table.setStyle(table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    alternating_colors()
