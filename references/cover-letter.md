# Cover letters

Write one only when the posting requires it or the user asks.

## Content

- Follow the employer's own prompts and word limits first. Otherwise aim for 150 to 250 words on one page.
- Open with the specific role and one concrete responsibility from the posting that the applicant can do.
- Give one or two examples from the facts file: what the applicant did, the method, and a documented result or deliverable. Name prior employers and projects as they really were.
- Explain briefly why this employer's work fits, using something specific to the team or product rather than generic praise.
- Close in one or two sentences. No restated resume, no filler.

## Accuracy

- Every fact must trace back to the facts file or the user's words. No invented motivations, metrics or anecdotes.
- Keep a prototype distinct from a completed study, a team result distinct from the applicant's own part, and a correlation distinct from a causal effect.
- Respect data rules in the profile, for example no figures from licensed data.

## Rendering

1. Save the plain-text body with a blank line between paragraphs (`cover_letter_text.txt` in the role folder).
2. Run:
   ```bash
   python3 "$skill_dir/scripts/render_cover_letter.py" --profile profile.md --body path/to/cover_letter_text.txt --out "path/to/First_Last_Employer_Cover_Letter.pdf"
   ```
   Set `skill_dir` to the installed skill folder. The script fills `templates/cover-letter.tex`, escapes LaTeX special characters and compiles in a temporary directory. It needs `pdflatex`, `xelatex` or `tectonic`.
3. Reopen the PDF. Check that it is one page, that its text can be extracted (`pdftotext`), that it names the right employer and role, and that it has no placeholders, stale names, or duplicated header or signature.
