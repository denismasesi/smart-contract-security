"""Draw the ten-unit case as an accessible, self-contained GitHub figure."""
import csv
from html import escape


def draw(folder):
    with (folder / "payouts.csv").open(encoding="utf-8", newline="") as source:
        rows = [row for row in csv.DictReader(source) if row["initial_units"] == "10"]
    if len(rows) != 3:
        raise ValueError("The illustration requires the three turns of the ten-unit case.")
    ink, pale, mint, gold = "#0b2032", "#bcd1df", "#58e0c2", "#ffc16b"
    white = "#f5f9fc"
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="458" '
        'viewBox="0 0 1100 458" role="img" aria-labelledby="title desc">',
        '<title id="title">Ten units split between three equal shares</title>',
        '<desc id="desc">Each turn pays one share. Payouts are three, three and four. '
        'The remaining balance falls from ten to seven to four to zero.</desc>',
        f'<rect width="1100" height="458" rx="16" fill="{ink}"/>',
        '<g font-family="Arial, Helvetica, sans-serif">',
    ]

    def label(x, y, text, size, color=pale, bold=False, anchor="start", spacing=0):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
                     f'font-weight="{700 if bold else 400}" fill="{color}" '
                     f'letter-spacing="{spacing}">{escape(str(text))}</text>')

    label(46, 46, "01    /    VAULT ACCOUNTING", 16, mint, True, spacing=2)
    label(46, 99, "Ten units, three equal shares", 41, white, True)
    label(46, 140, "Each holder redeems one share. The pool rounds down and recalculates after each turn.", 21)
    for x, heading, align in ((46, "TURN", "start"), (175, "UNITS ÷ SHARES", "start"),
                              (425, "PAYOUT", "start"), (799, "PAID", "end"), (1047, "LEFT IN POOL", "end")):
        label(x, 200, heading, 16, pale, True, align, 1.4)
    for i, row in enumerate(rows):
        y = 251 + 75 * i
        a, s, p, left = [int(row[k]) for k in ("balance_before", "shares_before", "paid", "balance_after")]
        parts.append(f'<path d="M46 {y-36} H1052" stroke="#2b4558" stroke-width="1.5"/>')
        label(46, y+9, ("First", "Second", "Last")[i], 24, white, True)
        label(175, y+9, f"{a} ÷ {s}", 26, white)
        for j in range(p):
            x = 425 + 73*j
            color = gold if j == 3 else mint
            parts.append(f'<rect x="{x}" y="{y-19}" width="64" height="40" rx="6" fill="{color}"/>')
            label(x+32, y+9, "1", 23, ink, True, "middle")
        label(799, y+10, p, 28, gold if p == 4 else mint, True, "end")
        label(1047, y+10, left, 28, white, True, "end")
    parts.extend(["</g>", "</svg>", ""])
    (folder / "payouts.svg").write_text("\n".join(parts), encoding="utf-8", newline="\n")
