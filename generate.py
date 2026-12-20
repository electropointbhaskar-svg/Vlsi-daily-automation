
from PIL import Image, ImageDraw, ImageFont
from datetime import date
import os
import math

W, H = 1080, 1350
BG = "#0B1020"
PANEL = "#151F35"
WHITE = "#F4F7FF"
CYAN = "#36D9F5"
YELLOW = "#FFD166"
MUTED = "#AAB7D0"
GREEN = "#65E6A5"

topics = [
    {
        "title": "2:1 MULTIPLEXER",
        "subtitle": "Select one of two inputs",
        "equation": "Y = S' A + S B",
        "points": [
            "A multiplexer is a digital data selector.",
            "It has two data inputs: A and B.",
            "Select S decides which input reaches Y.",
            "S = 0  ->  Y = A",
            "S = 1  ->  Y = B"
        ],
        "example": "If A = 1, B = 0 and S = 0, then Y = 1.",
        "takeaway": "A MUX selects data; it does not store data."
    },
    {
        "title": "D FLIP-FLOP",
        "subtitle": "One bit of clocked storage",
        "equation": "Q(next) = D",
        "points": [
            "A D flip-flop stores one bit of data.",
            "It samples D on the active clock edge.",
            "Q holds its value between active edges.",
            "It is a basic building block of registers.",
            "Flip-flops are used in sequential logic."
        ],
        "example": "At the active clock edge, if D = 1, Q becomes 1.",
        "takeaway": "A flip-flop stores state."
    },
    {
        "title": "CLOCK DIVIDER",
        "subtitle": "Generate a slower clock",
        "equation": "f(out) = f(in) / N",
        "points": [
            "A clock divider reduces clock frequency.",
            "Counters can be used to divide a clock.",
            "A divide-by-2 toggles output every input cycle.",
            "Duty cycle depends on the divider design.",
            "Clock timing must be checked carefully."
        ],
        "example": "A 100 MHz clock divided by 2 gives 50 MHz.",
        "takeaway": "Frequency division creates a slower clock."
    },
    {
        "title": "SETUP & HOLD TIME",
        "subtitle": "Timing requirements of a flip-flop",
        "equation": "Data must be stable",
        "points": [
            "Setup time: data stable before clock edge.",
            "Hold time: data stable after clock edge.",
            "Violations can cause metastability.",
            "STA checks setup and hold constraints.",
            "Both checks are essential for timing closure."
        ],
        "example": "Data changing too close to the clock edge can cause a violation.",
        "takeaway": "Correct timing protects reliable data capture."
    },
    {
        "title": "FINITE STATE MACHINE",
        "subtitle": "Control logic using states",
        "equation": "Next State = f(State, Input)",
        "points": [
            "An FSM contains a finite number of states.",
            "Inputs influence state transitions.",
            "Outputs depend on state or inputs.",
            "Moore outputs depend on the current state.",
            "Mealy outputs depend on state and inputs."
        ],
        "example": "A traffic light controller can be designed as an FSM.",
        "takeaway": "FSMs organize control behavior."
    },
    {
        "title": "SYNCHRONOUS FIFO",
        "subtitle": "First In, First Out data storage",
        "equation": "First written -> First read",
        "points": [
            "FIFO stores data in a queue.",
            "Write pointer tracks the next write location.",
            "Read pointer tracks the next read location.",
            "Full indicates no space for another write.",
            "Empty indicates no data available to read."
        ],
        "example": "Data written as 10, 20, 30 is read in that order.",
        "takeaway": "FIFO preserves data order."
    },
    {
        "title": "CLOCK DOMAIN CROSSING",
        "subtitle": "Transfer signals between clock domains",
        "equation": "CDC = Clock Domain Crossing",
        "points": [
            "Different clock domains may be asynchronous.",
            "Direct sampling can cause metastability.",
            "A synchronizer helps transfer single-bit signals.",
            "Multi-bit transfers need suitable CDC methods.",
            "CDC analysis finds unsafe crossings."
        ],
        "example": "A two-flop synchronizer is commonly used for a single-bit control signal.",
        "takeaway": "Safe clock-domain crossing is essential."
    }
]

def font(size, bold=False):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"
        if bold else
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"
    ]
    for path in paths:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def fit_text(draw, text, fnt, max_width):
    words = text.split()
    lines, line = [], ""
    for word in words:
        test = (line + " " + word).strip()
        if draw.textbbox((0, 0), test, font=fnt)[2] <= max_width:
            line = test
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines

def main():
    today = date.today()
    topic = topics[(today - date(2026, 12, 20)).days % len(topics)]

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Background decoration
    for x in range(40, W, 80):
        for y in range(40, H, 80):
            d.ellipse((x, y, x + 3, y + 3), fill="#25334D")

    # Header
    d.rounded_rectangle((55, 45, 1025, 130), 24, fill=PANEL)
    d.text((85, 68), "VLSI DAILY", font=font(35, True), fill=CYAN)
    d.text((730, 78), today.strftime("%d %b %Y"),
           font=font(22, True), fill=MUTED)

    d.text((65, 175), "DIGITAL DESIGN CONCEPT",
           font=font(23, True), fill=YELLOW)

    d.text((65, 220), topic["title"],
           font=font(55, True), fill=WHITE)

    d.text((68, 295), topic["subtitle"],
           font=font(27), fill=CYAN)

    # MUX diagram for the first concept
    if topic["title"] == "2:1 MULTIPLEXER":
        d.rounded_rectangle((65, 355, 1015, 620), 28,
                            fill=PANEL, outline="#304461", width=3)

        d.text((95, 380), "HOW IT WORKS",
               font=font(22, True), fill=YELLOW)

        d.text((115, 450), "A", font=font(32, True), fill=CYAN)
        d.text((115, 535), "B", font=font(32, True), fill=CYAN)

        d.line((165, 465, 390, 465), fill=CYAN, width=6)
        d.line((165, 550, 390, 550), fill=CYAN, width=6)

        d.polygon([(390, 420), (390, 585), (610, 505)],
                  fill="#233C5B", outline=CYAN)
        d.text((445, 475), "MUX", font=font(36, True), fill=WHITE)

        d.text((300, 565), "S", font=font(25, True), fill=YELLOW)
        d.line((325, 580, 450, 580), fill=YELLOW, width=4)

        d.line((610, 505, 830, 505), fill=GREEN, width=6)
        d.text((850, 480), "Y", font=font(35, True), fill=GREEN)

        d.text((95, 590), "2 inputs  |  1 select  |  1 output",
               font=font(18), fill=MUTED)

    else:
        d.rounded_rectangle((65, 355, 1015, 520), 28,
                            fill=PANEL, outline="#304461", width=3)
        d.text((95, 390), "KEY EQUATION",
               font=font(22, True), fill=YELLOW)
        d.text((95, 440), topic["equation"],
               font=font(38, True), fill=CYAN)

    # Explanation panel
    panel_top = 650 if topic["title"] == "2:1 MULTIPLEXER" else 550
    d.rounded_rectangle((65, panel_top, 1015, panel_top + 365),
                        28, fill=PANEL, outline="#304461", width=3)

    d.text((95, panel_top + 28), "CONCEPT EXPLAINED",
           font=font(25, True), fill=YELLOW)

    y = panel_top + 85
    for point in topic["points"]:
        d.ellipse((100, y + 8, 114, y + 22), fill=CYAN)
        lines = fit_text(d, point, font(23), 820)
        for line in lines:
            d.text((135, y), line, font=font(23), fill=WHITE)
            y += 34
        y += 12

    # Example
    ex_y = panel_top + 390
    d.rounded_rectangle((65, ex_y, 1015, ex_y + 130),
                        24, fill="#182B37", outline=GREEN, width=2)
    d.text((95, ex_y + 18), "QUICK EXAMPLE",
           font=font(21, True), fill=GREEN)

    example_lines = fit_text(d, topic["example"], font(22), 850)
    for i, line in enumerate(example_lines[:2]):
        d.text((95, ex_y + 58 + i * 30), line,
               font=font(22), fill=WHITE)

    # Takeaway
    take_y = ex_y + 155
    d.rounded_rectangle((65, take_y, 1015, take_y + 90),
                        20, fill="#263047")
    d.text((90, take_y + 15), "REMEMBER",
           font=font(18, True), fill=YELLOW)
    takeaway_lines = fit_text(d, topic["takeaway"], font(22), 820)
    for i, line in enumerate(takeaway_lines[:2]):
        d.text((260, take_y + 15 + i * 28), line,
               font=font(22, True), fill=WHITE)

    # Footer
    d.line((65, 1270, 1015, 1270), fill="#304461", width=2)
    d.text((70, 1290), "ELECTROPOINT BHASKAR",
           font=font(22, True), fill=CYAN)
    d.text((720, 1293), "LEARN • DESIGN • VERIFY",
           font=font(17, True), fill=MUTED)

    os.makedirs("output", exist_ok=True)
    img.save("output/daily-vlsi.png", quality=95)
    print("Created output/daily-vlsi.png")

if __name__ == "__main__":
    main()

