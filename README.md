# job-application

An agent skill for applying to jobs and internships with an AI coding agent (Claude Code, Codex, or any agent that reads `SKILL.md` skills).

You send a posting link. The agent:

1. finds the **official** posting and checks whether you are eligible (degree, graduation window, sponsorship, location, application caps) before doing any work;
2. picks the right resume variant or tailors a copy, using only facts you wrote down;
3. writes a cover letter if one is required, and renders it to a one-page PDF;
4. prefills the application form in your own browser session and hands it back to you;
5. logs the application in a spreadsheet tracker once you confirm you submitted.

It is built around one principle: **the agent prepares, you decide.** It never signs in for you, never enters verification codes, never accepts terms or e-signatures on your behalf, never clicks the final submit, and never invents experience.

## What's inside

```
job-application/
├── SKILL.md                      # the workflow the agent follows
├── references/
│   ├── portals.md                # public job APIs and form quirks (Greenhouse, Oracle HCM, Workday, Airtable, ...)
│   ├── cover-letter.md           # how letters are written and checked
│   └── tracker.md                # tracker columns and safe-editing rules
├── templates/
│   ├── profile.example.md        # your answers to the questions every form asks
│   ├── cover-letter.tex          # one-page LaTeX letter
│   └── tracker_template.xlsx     # empty tracker with an ApplicationLog table
└── scripts/
    ├── render_cover_letter.py    # plain text -> PDF letter
    └── make_tracker_template.py  # regenerates the tracker template
```

## Install

Copy or clone the folder into your agent's skills directory:

```bash
# Claude Code
git clone https://github.com/jiamingzhang36/job-application-skill.git ~/.claude/skills/job-application

# Codex
git clone https://github.com/jiamingzhang36/job-application-skill.git ~/.codex/skills/job-application
```

Then set up a workspace folder for your own materials (keep it **outside** this repo):

```bash
mkdir -p ~/Applications && cp ~/.claude/skills/job-application/templates/profile.example.md ~/Applications/profile.md
```

Fill in `profile.md`: contact details, graduation date, work authorization, standing answers, self-identification choices (or "prefer not to say"), and the paths to your resume PDFs, the facts file and the tracker.

### Requirements

- A browser tool the agent can drive in your session (for example Claude in Chrome) for form filling.
- Python 3 with `openpyxl` for the tracker.
- A LaTeX engine (`pdflatex`, `xelatex` or `tectonic`) for cover letters, plus `pdftotext`/`pdfinfo` (poppler) for checks.

## Use

Open your agent in the workspace folder and say things like:

- "Apply to this: https://job-boards.greenhouse.io/acme/jobs/123"
- "Are there similar PhD internships at banks? Check that they're open and that I'm eligible."
- "I submitted it." → the tracker row is added
- "Got a rejection from Acme for 123." → the row is updated

## Privacy

This repository contains no personal data, and it should stay that way. Your `profile.md`, resumes, transcripts, applications and tracker belong in your workspace, not here. The `.gitignore` blocks the usual file names in case you keep them nearby by mistake.

## Limitations

- Job sites change. The API endpoints in `references/portals.md` are public but undocumented and may break.
- The agent can only use the browser and tools your setup gives it, and only on sites you allow.
- Always review the form before you submit. You are responsible for what you send.

## License

MIT. See [LICENSE](LICENSE).

---

## 中文说明

这是一个给 AI 编程助手（Claude Code、Codex 等）用的求职申请 skill。给它一个岗位链接，它会：

1. 先找到官网岗位，核对资格：学位、毕业时间、签证担保、地点、投递次数上限。
2. 挑选或改写简历，只用你自己写下的经历。
3. 需要时写一页的求职信。
4. 在你自己的浏览器里预填申请表。
5. 你确认提交后，再更新投递追踪表。

登录、验证码、条款同意、电子签名和最终提交都由你本人完成。它不会编造任何经历。

安装方法：把文件夹复制到 `~/.claude/skills/` 或 `~/.codex/skills/` 下。然后把 `templates/profile.example.md` 复制到你自己的工作目录并改名为 `profile.md`，按里面的提示填好。个人资料不要放进这个仓库。
