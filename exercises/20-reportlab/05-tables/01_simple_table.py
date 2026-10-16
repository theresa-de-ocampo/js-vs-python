from pathlib import Path

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table


def simple_table():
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

    table = Table(data)
    story.append(table)

    doc.build(story)


if __name__ == "__main__":
    simple_table()
