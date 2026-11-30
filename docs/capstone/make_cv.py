#!/usr/bin/env python3
"""Render docs/capstone/cv.html to docs/site/cv.pdf (A4) with Playwright's Chromium."""
import os
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = os.path.join(HERE, "cv.html")
OUT = os.path.join(ROOT, "docs", "site", "cv.pdf")

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page()
    pg.goto("file://" + SRC)
    pg.pdf(path=OUT, format="A4", prefer_css_page_size=True, print_background=True)
    b.close()
print("cv:", OUT)
