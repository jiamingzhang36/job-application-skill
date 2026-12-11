#!/usr/bin/env python3
"""Render a plain-text cover letter body into a one-page PDF.

Usage:
  python3 render_cover_letter.py --profile profile.md --body letter.txt --out Letter.pdf
  python3 render_cover_letter.py --name "Alex Example" --contact "a@x.edu | 555" --body letter.txt --out Letter.pdf

The body is plain text with a blank line between paragraphs. Name and contact
come from the "## Contact" section of profile.md unless given on the command line.
"""
import argparse
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "templates" / "cover-letter.tex"

LATEX_SPECIAL = {
    "\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
    "_": r"\_", "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
}


def escape(text: str) -> str:
    text = "".join(LATEX_SPECIAL.get(ch, ch) for ch in text)
    return text.replace("—", "---").replace("–", "--")


def read_contact(profile: pathlib.Path):
    fields = {}
    section = None
    for line in profile.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
        elif section == "contact":
            m = re.match(r"-\s*([^:]+):\s*(.+)", line)
            if m:
                fields[m.group(1).strip().lower()] = m.group(2).strip()
    name = fields.get("name", "")
    parts = [fields.get(k) for k in ("email", "phone", "linkedin")]
    parts = [p for p in parts if p and p.lower() not in ("none", "ask")]
    return name, " · ".join(parts)


def find_engine():
    for engine in ("pdflatex", "xelatex", "tectonic"):
        if shutil.which(engine):
            return engine
    sys.exit("No LaTeX engine found (need pdflatex, xelatex or tectonic).")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--body", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--profile")
    ap.add_argument("--name")
    ap.add_argument("--contact")
    today = datetime.date.today()
    ap.add_argument("--date", default=f"{today:%B} {today.day}, {today.year}")
    args = ap.parse_args()

    name, contact = ("", "")
    if args.profile:
        name, contact = read_contact(pathlib.Path(args.profile))
    name = args.name or name
    contact = args.contact or contact
    if not name:
        sys.exit("Name missing: pass --name or a profile with a Contact section.")

    body = pathlib.Path(args.body).read_text(encoding="utf-8").strip()
    if not body:
        sys.exit("Cover letter body is empty.")
    paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", body) if p.strip()]
    values = {
        "NAME": escape(name),
        "CONTACT": escape(contact),
        "DATE": escape(args.date),
        "BODY": "\n\n".join(escape(p) for p in paragraphs),
    }
    tex = re.sub(r"<<(NAME|CONTACT|DATE|BODY)>>", lambda match: values[match[1]],
                 TEMPLATE.read_text(encoding="utf-8"))

    engine = find_engine()
    out = pathlib.Path(args.out).resolve()
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "letter.tex"
        src.write_text(tex, encoding="utf-8")
        cmd = [engine, "letter.tex"] if engine == "tectonic" else [engine, "-interaction=nonstopmode", "-halt-on-error", "letter.tex"]
        result = subprocess.run(cmd, cwd=tmp, capture_output=True, text=True)
        pdf = pathlib.Path(tmp) / "letter.pdf"
        if result.returncode != 0 or not pdf.exists():
            sys.exit("LaTeX failed:\n" + result.stdout[-2000:] + result.stderr[-2000:])
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(pdf, out)
    print(out)


if __name__ == "__main__":
    main()
