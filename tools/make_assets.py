#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL), reflecting the dark UI. Deterministic."""
import math, os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = "#ff7b7b"; ACCENT2 = "#ffb3ab"; BG = "#1c0a0d"; MOTIF = "ecg"
TITLE = "Caregiver Guide"; NUM = "1166"; SCORE = "76"
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, size)
    return ImageFont.load_default()
def frame(t):
    img = Image.new("RGB", (1200, 675), BG); d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([50, 45, 1150, 630], 36, fill=(255,255,255,18), outline=(255,255,255,60), width=2)
    if MOTIF == "sunrise":
        cx, cy = 950, 470; r = 90 + int(18*math.sin(t*6.28))
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=ACCENT)
        for i in range(5): d.line([cx-190, cy+40+i*26, cx+190, cy+40+i*26], fill=ACCENT2, width=6)
    elif MOTIF == "constellation":
        pts = [(760,480),(860,300),(960,390),(1080,190)]
        d.line(pts, fill=ACCENT, width=4)
        for i,(x,y) in enumerate(pts):
            r = 12 + int(5*math.sin(t*6.28+i)); d.ellipse([x-r,y-r,x+r,y+r], fill=ACCENT2 if i%2 else ACCENT)
    elif MOTIF == "leaves":
        for i in range(5):
            x, y = 800+i*70, 430-int(60*math.sin(t*6.28+i*1.2))
            d.ellipse([x-28,y-70,x+28,y+70], fill=ACCENT if i%2 else ACCENT2)
    else:
        pts = [(680,400),(790,400),(830,300),(880,500),(920,400),(1120,400)]
        d.line(pts[:2+int(t*4)%5], fill=ACCENT, width=9, joint="curve")
    d.text((90, 90), "ARA " + NUM, font=font(34), fill=ACCENT)
    d.text((90, 150), TITLE, font=font(58), fill=(244,246,251))
    d.text((90, 300), SCORE, font=font(150), fill=ACCENT)
    d.text((95, 480), "EN / PT / ES - local - 127.0.0.1", font=font(32), fill=(185,192,212))
    for i, w in enumerate((420, 320, 240)):
        d.rounded_rectangle([90, 540+i*0, 90+int(w*(0.4+0.6*t)), 562], 10, fill=ACCENT if i==0 else ACCENT2)
    return img
if __name__ == "__main__":
    frame(0.5).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
