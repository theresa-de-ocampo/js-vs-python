from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle


def table_cell_alignment():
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
            ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.black),
            ("BOX", (0, 0), (-1, -1), 0.25, colors.black),
            ("ALIGN", (0, 0), (0, -1), "CENTER"),  # first column
            ("VALIGN", (1, 0), (1, -1), "MIDDLE"),  # second column
            ("ALIGN", (2, 0), (2, -1), "CENTER"),  # middle column
            ("VALIGN", (2, 0), (2, -1), "MIDDLE"),  # middle column
            ("ALIGN", (-1, 0), (-1, -1), "RIGHT"),  # last column
        ]
    )

    table = Table(
        data,
        colWidths=[55 for x in range(5)],
        rowHeights=[45 for x in range(len(data))],
    )
    table.setStyle(table_style)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    table_cell_alignment()
