"""Explainer cards for Ep 28: 1280x720 RGBA PNGs with a left-side panel, plus qtrle .mov renders.

usage: .venv/bin/python cards.py            -> cards/<name>.png
       .venv/bin/python cards.py <name> <dur>  -> cards/<name>_<dur>.mov (fade in/out, exact length)
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
ACC = (255, 210, 74, 255)
WHITE = (255, 255, 255, 255)
GREY = (205, 205, 210, 255)
DIM = (150, 150, 158, 255)
RED = (255, 96, 96, 255)
GREEN = (120, 220, 150, 255)
PANEL = (13, 13, 17, 228)
BLACK_F = "arialblack.ttf"
BOLD_F = "arialbold.ttf"
UNI_F = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
REG_F = "/System/Library/Fonts/Supplemental/Arial.ttf"
PX, PW = 28, 450
os.makedirs("cards", exist_ok=True)


def font(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textbbox((0, 0), t, font=f)[2] <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


class Card:
    def __init__(self, kicker, title, height=None):
        self.img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)
        top = 64
        self.top = top
        self.x = PX + 30
        self.y = top + 26
        self.d.text((self.x, self.y), kicker, font=font(BOLD_F, 20), fill=ACC)
        self.y += 30
        for ln in wrap(self.d, title, font(BLACK_F, 27), PW - 56):
            self.d.text((self.x, self.y), ln, font=font(BLACK_F, 27), fill=WHITE)
            self.y += 34
        self.y += 10

    def text(self, s, size=20, fill=GREY, f=REG_F, gap=6, maxw=None):
        ft = font(f, size)
        for ln in wrap(self.d, s, ft, maxw or PW - 56):
            self.d.text((self.x, self.y), ln, font=ft, fill=fill)
            self.y += size + gap
        self.y += 4

    def mono(self, s, size=24, fill=WHITE):
        self.d.text((self.x, self.y), s, font=font(UNI_F, size), fill=fill)
        self.y += size + 10

    def bullet(self, s, size=19, fill=GREY, dot=ACC):
        self.d.ellipse([(self.x + 2, self.y + 8), (self.x + 10, self.y + 16)], fill=dot)
        ft = font(REG_F, size)
        for i, ln in enumerate(wrap(self.d, s, ft, PW - 80)):
            self.d.text((self.x + 22, self.y), ln, font=ft, fill=fill)
            self.y += size + 5
        self.y += 5

    def big(self, num, label, fill=WHITE):
        self.d.text((self.x, self.y), num, font=font(BLACK_F, 38), fill=fill)
        nw = self.d.textbbox((0, 0), num, font=font(BLACK_F, 38))[2]
        self.d.text((self.x + nw + 12, self.y + 16), label, font=font(REG_F, 18), fill=GREY)
        self.y += 50

    def box(self, s, fill, text_fill=WHITE, w=None, h=40, size=18, f=BOLD_F):
        w = w or PW - 60
        self.d.rounded_rectangle([(self.x, self.y), (self.x + w, self.y + h)], radius=10, fill=fill)
        ft = font(f, size)
        bb = self.d.textbbox((0, 0), s, font=ft)
        self.d.text((self.x + (w - bb[2]) / 2, self.y + (h - bb[3] - bb[1]) / 2), s, font=ft, fill=text_fill)
        self.y += h

    def arrow(self, label="", h=34):
        cx = self.x + (PW - 60) / 2
        self.d.line([(cx, self.y + 4), (cx, self.y + h - 8)], fill=ACC, width=3)
        self.d.polygon([(cx - 7, self.y + h - 10), (cx + 7, self.y + h - 10), (cx, self.y + h - 2)], fill=ACC)
        if label:
            self.d.text((cx + 14, self.y + 6), label, font=font(REG_F, 16), fill=DIM)
        self.y += h

    def save(self, name):
        base = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        bd = ImageDraw.Draw(base)
        bottom = self.y + 22
        bd.rounded_rectangle([(PX, self.top), (PX + PW, bottom)], radius=22, fill=PANEL)
        bd.rounded_rectangle([(PX, self.top + 26), (PX + 7, bottom - 26)], radius=4, fill=ACC)
        base.alpha_composite(self.img)
        base.save(f"cards/{name}.png")


def c_card():
    c = Card("THE LAB'S OWN SAFETY CARD", "ASTRA 6.2  →  6.3", 430)
    c.text("Goes ahead past a warning or permission wall", 19)
    c.big("17% → 29%", "", ACC)
    c.text("Gives in to a repeated prompt-injection attack", 19)
    c.big("26% → 41%", "", ACC)
    c.text("The lab says the slips are concentrated in low-severity actions.", 17, DIM)
    c.save("c_card")


def c_factory():
    c = Card("JACKSON'S AGENT FACTORY", "FIVE PARTS, ONE PROJECT", 470)
    steps = [("1  Requirements doc", GREY), ("2  Intake: Slack channels, people to ask", GREY),
             ("3  Black box feeds the harness", GREY), ("4  Executors, one per repo", ACC),
             ("5  Output: proof that it works", GREEN)]
    for i, (s, col) in enumerate(steps):
        c.box(s, (70, 56, 20, 255) if col == ACC else (40, 40, 48, 255), col, h=36, size=17)
        if i < len(steps) - 1:
            c.arrow("", 24)
    c.text("Findings flow back into the requirements doc. A five-minute tick keeps it moving.", 17, DIM)
    c.save("c_factory")


def c_conj():
    c = Card("CLAUDE CONJECTURES", "AGENTS READ THE GENOME DATA", 450)
    c.bullet("Thousands of agents, two months, public genome and protein data", 19, WHITE)
    c.bullet("Several hundred leads. None confirmed by experiment", 19, WHITE)
    c.big("$100M", "in grants to test them", ACC)
    c.text("Per project: $120,000 cash + $100,000 in Claude credits. Results due public in six months, failures included.", 17, DIM)
    c.save("c_conj")


def c_shark():
    c = Card("THE SHARK LEAD", "A SMELL RECEPTOR FAMILY NOBODY COUNTED", 420)
    c.big("92–98%", "of nose receptor activity", ACC)
    c.big("1,270", "genes in the zebra shark")
    c.bullet("Seen in four species")
    c.bullet("The University of Chicago is testing it")
    c.text("An untested lead, not a discovery.", 17, DIM)
    c.save("c_shark")


def c_ecc():
    c = Card("CURVE WATCH", "TWO STORIES, NOT ONE", 480)
    c.box("1  THE PREPRINT  ·  DEC 16", (70, 56, 20, 255), ACC, h=36, size=17)
    c.y += 8
    c.bullet("37 pages, mostly AI-written, checked by no human")
    c.bullet("At Bitcoin's key size: far more work than the old method")
    c.box("2  DRAKE'S WARNING", (90, 30, 30, 255), RED, h=36, size=17)
    c.y += 8
    c.bullet("BN254, the curve under Tornado Cash's proofs")
    c.bullet("A different curve from Bitcoin's. Details unpublished")
    c.text("Nobody has shown a practical break of Bitcoin's curve.", 17, DIM)
    c.save("c_ecc")


def c_trace():
    c = Card("THE TRACE ACT  ·  H.R. 11301", "A LOG OF WHO DOWNLOADS", 450)
    c.bullet("Covers models from China, Russia, Iran and North Korea, and anything built from them", 19, WHITE)
    c.bullet("To download: name, email, phone. No ID document", 19, WHITE)
    c.bullet("The site logs your IP and keeps it two years", 19, WHITE)
    c.bullet("U.S. models are not covered", 19, WHITE)
    c.text("A bill, not a law. This Congress ends Jan 3.", 17, DIM)
    c.save("c_trace")


def c_idlist():
    c = Card("WHAT ALREADY NEEDS ID IN THE U.S.", "AND WHAT GETS KEPT", 480)
    rows = [("Bank or exchange account", "ID + SSN, kept 5 years", WHITE),
            ("Gun from a dealer", "photo ID + background check", WHITE),
            ("Sudafed", "photo ID, logged 2 years", ACC),
            ("Drone over 250 g", "name and address", WHITE),
            ("Ham radio", "exam and license", WHITE),
            ("Burner phone, cloud server", "nothing", GREEN),
            ("Software or a model, today", "nothing", GREEN)]
    for a, b, col in rows:
        c.d.text((c.x, c.y), a, font=font(BOLD_F, 17), fill=WHITE)
        c.y += 22
        c.d.text((c.x + 14, c.y), b, font=font(REG_F, 16), fill=col)
        c.y += 27
    c.save("c_idlist")


def c_ledger():
    c = Card("LEDGER'S BAD RANDOM NUMBER", "THE LAST SIX BITS NEVER CHANGED", 450)
    c.text("Every Taproot signature needs a fresh random number.", 18)
    bx, by, s, g = c.x, c.y + 4, 34, 5
    bits = ["?", "?", "?", "…", "0", "0", "0", "0", "0", "1"]
    for i, b in enumerate(bits):
        x0 = bx + i * (s + g)
        fixed = i >= 4
        c.d.rounded_rectangle([(x0, by), (x0 + s, by + s + 6)], radius=7,
                              fill=(90, 30, 30, 255) if fixed else (40, 40, 48, 255))
        bb = c.d.textbbox((0, 0), b, font=font(BLACK_F, 20))
        c.d.text((x0 + (s - bb[2]) / 2, by + 6), b, font=font(BLACK_F, 20), fill=RED if fixed else GREY)
    c.y = by + s + 22
    c.d.text((bx, c.y), "random", font=font(REG_F, 15), fill=DIM)
    c.d.text((bx + 4 * (s + g), c.y), "always the same", font=font(BOLD_F, 15), fill=RED)
    c.y += 32
    c.bullet("Each signature leaks a little of the key")
    c.bullet("A few dozen signatures from one address is enough")
    c.text("Update, then move to a new seed. Seed phrases and other address types are fine.", 17, DIM)
    c.save("c_ledger")


ALL = [c_card, c_factory, c_conj, c_shark, c_ecc, c_trace, c_idlist, c_ledger]

if __name__ == "__main__":
    if len(sys.argv) == 1:
        for fn in ALL:
            fn()
        print("wrote", len(ALL), "cards")
    else:
        name, dur = sys.argv[1], float(sys.argv[2])
        out = f"cards/{name}_{dur:g}.mov"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", f"{dur}",
                        "-i", f"cards/{name}.png",
                        "-vf", f"format=rgba,fade=t=in:st=0:d=0.35:alpha=1,fade=t=out:st={dur - 0.35}:d=0.35:alpha=1",
                        "-frames:v", str(round(dur * 30)), "-c:v", "qtrle", "-pix_fmt", "argb", out], check=True)
        print(out)
