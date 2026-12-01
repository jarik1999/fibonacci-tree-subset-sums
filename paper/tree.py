"""Draw the first three levels of the binary index tree for the paper."""

from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.pdfgen.canvas import Canvas


def main():
    output = Path(__file__).with_name("tree.pdf")
    canvas = Canvas(str(output), pagesize=(360, 101), invariant=True)
    canvas.setTitle("The binary indices in the third Fibonacci subset")
    points = {
        1: (180, 87),
        2: (99, 50), 3: (261, 50),
        4: (50, 13), 5: (148, 13), 6: (212, 13), 7: (310, 13),
    }
    canvas.setLineWidth(0.9)
    canvas.setStrokeColor(HexColor("#889599"))
    for index in range(2, 8):
        canvas.line(*points[index // 2], *points[index])
    for index, (x, y) in points.items():
        selected = index in (3, 4, 5)
        canvas.setFillColor(HexColor("#D8EBE9") if selected else white)
        canvas.setStrokeColor(HexColor("#185652") if selected else HexColor("#677374"))
        canvas.setLineWidth(1.8 if selected else 0.85)
        canvas.circle(x, y, 10.4, stroke=1, fill=1)
        canvas.setFont("Helvetica-Bold" if selected else "Helvetica", 10)
        canvas.setFillColor(HexColor("#153A38") if selected else HexColor("#263234"))
        canvas.drawCentredString(x, y - 3.4, str(index))
    canvas.showPage()
    canvas.save()


if __name__ == "__main__":
    main()
