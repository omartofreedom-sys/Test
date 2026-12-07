import sys
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

out = sys.argv[1]
F = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Body", F + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("Bold", F + "DejaVuSans-Bold.ttf"))

INK = HexColor("#2B2D42")
PINK = HexColor("#F25C8A")
BLUE = HexColor("#3A86FF")
GOLD = HexColor("#FFBE0B")
SOFT = HexColor("#F4F6FB")
LINE = HexColor("#9AA3B5")

W, H = letter
M = 54
c = canvas.Canvas(out, pagesize=letter)
c.setTitle("Money Skills Starter Pack - Kid Wealth Wizards")
c.setAuthor("Kid Wealth Wizards")


def header(title, sub, color, page, txt=white):
    c.setFillColor(color)
    c.roundRect(M, H - 118, W - 2 * M, 72, 14, fill=1, stroke=0)
    c.setFillColor(txt)
    c.setFont("Bold", 26)
    c.drawString(M + 20, H - 80, title)
    c.setFont("Body", 12)
    c.drawString(M + 20, H - 102, sub)
    c.setFont("Bold", 10)
    c.drawRightString(W - M - 20, H - 66, f"Activity {page} of 3")
    c.setFillColor(INK)
    c.setFont("Body", 11)
    c.drawString(M, H - 146, "Name: ______________________________      Date: ________________")


def footer(tip):
    c.setFillColor(SOFT)
    c.roundRect(M, 64, W - 2 * M, 50, 10, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont("Bold", 10)
    c.drawString(M + 14, 96, "Grown-up tip:")
    c.setFont("Body", 10)
    c.drawString(M + 100, 96, tip[0])
    c.drawString(M + 14, 80, tip[1])
    c.setFont("Body", 9)
    c.setFillColor(LINE)
    c.drawCentredString(W / 2, 40, "From The Ultimate Workbook Series  ·  kidwealthwizards.com  ·  Free to print for home or classroom use")


# ---------- Page 1: Needs or Wants ----------
header("Needs or Wants?", "Ages 4–8  ·  Circle N if it is a NEED. Circle W if it is a WANT.", PINK, 1)
items = ["Water", "Toy car", "Warm coat", "Candy", "Bed", "Video game",
         "Healthy food", "Stickers", "Shoes", "Ice cream", "Toothbrush", "New doll"]
cols, rows = 3, 4
gx, gy = M, H - 180
cw = (W - 2 * M - 2 * 16) / cols
ch = 94
for i, name in enumerate(items):
    r, col = divmod(i, cols)
    x = gx + col * (cw + 16)
    y = gy - (r + 1) * ch - r * 10
    c.setStrokeColor(LINE)
    c.setLineWidth(1.2)
    c.setFillColor(white)
    c.roundRect(x, y, cw, ch, 12, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont("Bold", 16)
    c.drawCentredString(x + cw / 2, y + ch - 34, name)
    c.setFont("Body", 9)
    c.setFillColor(LINE)
    c.drawCentredString(x + cw / 2, y + ch - 50, "(draw it here, if you like)")
    for j, (lab, colr) in enumerate((("N", BLUE), ("W", PINK))):
        cx = x + cw / 2 + (-28 if j == 0 else 28)
        c.setStrokeColor(colr)
        c.setLineWidth(2)
        c.circle(cx, y + 24, 15, fill=0, stroke=1)
        c.setFillColor(colr)
        c.setFont("Bold", 14)
        c.drawCentredString(cx, y + 19, lab)
y_q = gy - rows * ch - (rows - 1) * 10 - 34
c.setFillColor(INK)
c.setFont("Bold", 12)
c.drawString(M, y_q, "Think about it: Name one WANT you would save up for.")
c.setStrokeColor(LINE)
c.setLineWidth(1)
c.line(M, y_q - 26, W - M, y_q - 26)
footer(("Some items can be both. Ask \"Could we live without it?\"",
        "There is no single right answer; the talk is the lesson. Pairs with the Needs vs Wants Workbook."))
c.showPage()

# ---------- Page 2: Coin and Bill Match ----------
header("Coin and Bill Match", "Ages 6–8  ·  Draw a line from each coin or bill to how much it is worth.", BLUE, 2)
left = [("Penny", "coin", 26), ("Nickel", "coin", 30), ("Dime", "coin", 24),
        ("Quarter", "coin", 34), ("One-dollar bill", "bill", 0), ("Five-dollar bill", "bill", 0)]
right = ["25¢", "$5.00", "1¢", "$1.00", "10¢", "5¢"]
top = H - 200
step = 68
for i, (name, kind, rad) in enumerate(left):
    y = top - i * step
    if kind == "coin":
        c.setFillColor(HexColor("#C9A227") if name == "Penny" else HexColor("#C0C4CC"))
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        c.circle(M + 40, y, rad, fill=1, stroke=1)
    else:
        c.setFillColor(HexColor("#CDE8C4"))
        c.setStrokeColor(INK)
        c.setLineWidth(1.2)
        c.roundRect(M + 4, y - 18, 74, 36, 4, fill=1, stroke=1)
        c.setFillColor(INK)
        c.setFont("Bold", 13)
        c.drawCentredString(M + 41, y - 5, "$1" if "One" in name else "$5")
    c.setFillColor(INK)
    c.setFont("Bold", 14)
    c.drawString(M + 96, y - 5, name)
    c.setFillColor(BLUE)
    c.circle(M + 250, y, 5, fill=1, stroke=0)
for i, val in enumerate(right):
    y = top - i * step
    c.setFillColor(BLUE)
    c.circle(W - M - 150, y, 5, fill=1, stroke=0)
    c.setStrokeColor(LINE)
    c.setFillColor(SOFT)
    c.roundRect(W - M - 120, y - 20, 120, 40, 10, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont("Bold", 18)
    c.drawCentredString(W - M - 60, y - 7, val)
yb = top - 6 * step + 10
c.setFillColor(INK)
c.setFont("Bold", 12)
c.drawString(M, yb, "Bonus: You have 1 quarter, 1 dime and 2 pennies. How much money is that?")
c.setFont("Body", 12)
c.drawString(M, yb - 26, "Answer: ________ ¢")
footer(("Use real coins from your pocket or purse to make it hands-on.",
        "Bonus answer: 37¢. Pairs with the Counting Money Workbook."))
c.showPage()

# ---------- Page 3: My First Business Idea ----------
header("My First Business Idea", "Ages 8–12  ·  Plan a small business you could really start.", GOLD, 3, INK)
fields = [
    ("1. My business name is:", 1),
    ("2. What will I sell or do? (a product or a service)", 2),
    ("3. Who will buy it? (my customers)", 1),
    ("4. What supplies do I need?", 2),
]
y = H - 186
c.setFillColor(INK)
for label, lines in fields:
    c.setFont("Bold", 12)
    c.setFillColor(INK)
    c.drawString(M, y, label)
    c.setStrokeColor(LINE)
    c.setLineWidth(1)
    for k in range(lines):
        y -= 26
        c.line(M, y, W - M, y)
    y -= 30

# money math box
bx, bh = M, 168
by = y - bh + 14
c.setFillColor(SOFT)
c.setStrokeColor(GOLD)
c.setLineWidth(2)
c.roundRect(bx, by, W - 2 * M, bh, 12, fill=1, stroke=1)
c.setFillColor(INK)
c.setFont("Bold", 13)
c.drawString(bx + 16, by + bh - 24, "5. Money math")
rows3 = [
    ("It costs me", "$ ______ to make one."),
    ("I will charge", "$ ______ for one."),
    ("Profit on one = price − cost =", "$ ______"),
    ("If I sell 10, my profit is", "$ ______"),
]
yy = by + bh - 52
for a, b in rows3:
    c.setFont("Body", 12)
    c.drawString(bx + 16, yy, a)
    c.setFont("Bold", 12)
    c.drawString(bx + 270, yy, b)
    yy -= 28
y = by - 28
c.setFont("Bold", 12)
c.drawString(M, y, "6. A grown-up who will help me:")
c.setStrokeColor(LINE)
c.line(M + 236, y - 2, W - M, y - 2)
footer(("Lemonade, pet sitting, crafts and car washes are great first ideas.",
        "Get a grown-up's OK first, and never share your address. Pairs with the Entrepreneur Workbook."))
c.showPage()
c.save()
print("ok", out)
