# -*- coding: utf-8 -*-
"""Validator for web-slides single-file HTML decks."""

import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser


class SlideValidator(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.slides = []
        self.cur_slide = None
        self.section_depth = 0
        self.scripts = []
        self.in_script = False
        self.cur_script_parts = []
        self.external_refs = []
        self.all_ids = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if "id" in attr_dict and attr_dict["id"]:
            self.all_ids.append(attr_dict["id"])
        if tag == "script":
            src = attr_dict.get("src", "")
            if src.startswith(("http://", "https://")):
                self.external_refs.append(f"<script src={src}>")
            self.in_script = True
            self.cur_script_parts = []
        elif tag == "link":
            href = attr_dict.get("href", "")
            if attr_dict.get("rel") == "stylesheet" and href.startswith(("http://", "https://")):
                self.external_refs.append(f"<link href={href}>")

        if tag == "section":
            cls = attr_dict.get("class", "").split()
            if "slide" in cls and self.cur_slide is None:
                self.cur_slide = {
                    "index": len(self.slides) + 1,
                    "title": attr_dict.get("data-title", ""),
                    "section": attr_dict.get("data-section", ""),
                    "steps": set(),
                    "text_parts": [],
                }
                self.section_depth = 1
            elif self.cur_slide is not None:
                self.section_depth += 1

        if self.cur_slide is not None:
            for k in ("data-step", "data-step-only", "data-step-active"):
                if k in attr_dict:
                    try:
                        val = int(attr_dict[k])
                        self.cur_slide["steps"].add(val)
                    except ValueError:
                        self.cur_slide["steps"].add(-999)

    def handle_endtag(self, tag):
        if tag == "script" and self.in_script:
            self.scripts.append("".join(self.cur_script_parts))
            self.in_script = False
            self.cur_script_parts = []

        if tag == "section" and self.cur_slide is not None:
            self.section_depth -= 1
            if self.section_depth == 0:
                self.slides.append(self.cur_slide)
                self.cur_slide = None

    def handle_data(self, data):
        if self.in_script:
            self.cur_script_parts.append(data)
        elif self.cur_slide is not None:
            self.cur_slide["text_parts"].append(data)


def validate(path: str) -> int:
    if not os.path.exists(path):
        print(f"[FAIL] File not found: {path}")
        return 1

    with open(path, "r", encoding="utf-8") as f:
        html = f.read()

    errors = []
    warnings = []

    # 1. Core engine markers
    for marker in ("container-type: inline-size", "openPresenter", "toggleWhiteboard", "@media print"):
        if marker not in html:
            errors.append(f"Missing core engine feature: {marker}")

    # 2. Balanced <section> tags
    open_sec = len(re.findall(r"<section\b", html))
    close_sec = len(re.findall(r"</section>", html))
    if open_sec != close_sec:
        errors.append(f"Unbalanced <section> tags: open={open_sec}, close={close_sec}")

    # 3. Parse slides & metadata
    parser = SlideValidator()
    parser.feed(html)

    if parser.external_refs:
        errors.append(f"External network dependencies found (breaks offline): {parser.external_refs}")

    dup_main_ids = sorted({x for x in parser.all_ids if parser.all_ids.count(x) > 1})
    if dup_main_ids:
        errors.append(f"Duplicate id attributes in document: {dup_main_ids}")

    pv_match = re.search(r"function openPresenter\(\).*?presenterWin\.document\.close\(\);", html, re.S)
    if pv_match:
        pv_ids = re.findall(r'<[a-zA-Z0-9]+\b[^>]*\bid=["\']([^"\']+)["\']', pv_match.group(0))
        dup_pv_ids = sorted({x for x in pv_ids if pv_ids.count(x) > 1})
        if dup_pv_ids:
            errors.append(f"Duplicate id attributes in presenter view: {dup_pv_ids}")

    if not parser.slides:
        errors.append("No <section class='slide'> elements found")

    for s in parser.slides:
        idx = s["index"]
        if not s["title"]:
            errors.append(f"Slide {idx}: missing data-title")
        if not s["section"]:
            errors.append(f"Slide {idx}: missing data-section")
        if -999 in s["steps"]:
            errors.append(f"Slide {idx}: non-integer step attribute")
        pos_steps = sorted(x for x in s["steps"] if x > 0)
        if pos_steps:
            expected = list(range(1, max(pos_steps) + 1))
            if pos_steps != expected:
                errors.append(f"Slide {idx} ('{s['title']}'): non-contiguous steps {pos_steps}, expected {expected}")
        if any(x <= 0 and x != -999 for x in s["steps"]):
            errors.append(f"Slide {idx}: step index must be >= 1")

        txt = re.sub(r"\s+", "", "".join(s["text_parts"]))
        if len(txt) > 360:
            warnings.append(f"Slide {idx} ('{s['title']}'): high text density ({len(txt)} chars) - check for overflow")

    # 4. Inline JS syntax check
    node_bin = shutil.which("node")
    for idx, js_code in enumerate(parser.scripts, 1):
        if not js_code.strip():
            continue
        if node_bin:
            with tempfile.NamedTemporaryFile("w", suffix=".js", encoding="utf-8", delete=False) as tf:
                tf.write(js_code)
                tmp_js = tf.name
            try:
                res = subprocess.run([node_bin, "--check", tmp_js], capture_output=True, text=True, timeout=10)
                if res.returncode != 0:
                    errors.append(f"Inline script #{idx} JS syntax error:\n{res.stderr.strip()}")
            finally:
                if os.path.exists(tmp_js):
                    os.remove(tmp_js)

    for w in warnings:
        print(f"[WARN] {w}")
    if errors:
        for e in errors:
            print(f"[FAIL] {e}")
        return 1

    print(f"[PASS] {os.path.basename(path)}: {len(parser.slides)} slides, 0 errors, {len(warnings)} warnings")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python validate_deck.py <path-to-deck.html>")
        sys.exit(2)
    sys.exit(validate(sys.argv[1]))
