<div align="center">

# job-application

**Paste a job link. Your AI agent checks whether you qualify, prepares your materials, and fills out the application form. You review it and click submit.**

An open-source skill for [Claude Code](https://claude.com/claude-code), Codex, and other agents that load `SKILL.md` skills.

[English](#why) · [中文](#中文介绍)

</div>

---

## Why

Applying for internships and jobs is mostly repetitive work. You retype the same address into a different portal every time, pick a resume, fight dropdowns, and update a spreadsheet afterwards. Plenty can go wrong along the way:

- You spend an hour on an application, then find the line *"must not require sponsorship now or in the future"*.
- The posting you found on a job board closed two months ago.
- You upload last week's resume, which still names the wrong company.
- You click submit, close the tab, and never notice the email verification step that actually completes the application.

This skill hands the tedious parts to your agent and keeps every decision with you.

## What it does

```
 you: "Apply to this: https://jobs.example.com/12345"
   │
   ▼
 1. VERIFY     finds the official posting, checks degree level, graduation window,
               sponsorship, location, deadline and application caps
               → stops early if you're not eligible
   │
   ▼
 2. PREPARE    picks the right resume variant or tailors a copy from your own facts,
               writes a one-page cover letter if required, drafts answers to the short questions
   │
   ▼
 3. PREFILL    fills the form in your own browser, uploads files, checks every page
               → hands back to you before sign-in, verification codes, terms, signature, submit
   │
   ▼
 4. LOG        after you confirm you submitted, adds a row to your tracker spreadsheet
               (backed up first, every change checked)
```

It can also **search for similar roles** and report which ones are actually open and which you qualify for, with links to the official postings.

## Built to be trusted

| The agent will | The agent will never |
| --- | --- |
| Check eligibility before doing any work | Click the final submit button |
| Use only facts you wrote down | Invent experience, metrics or motivation |
| Show you every answer it entered | Enter passwords or verification codes |
| Leave uncertain questions blank and ask | Accept terms, e-signatures or attestations for you |
| Use your saved self-ID choices, otherwise "prefer not to say" | Guess at personal or demographic answers |
| Back up your tracker and check every edit | Log an application you haven't confirmed |

All your personal data lives in **one file on your machine** (`profile.md`). The skill itself contains none.

## How it compares

Most open-source job tools, such as [AIHawk](https://github.com/feder-cr/jobs_applier_ai_agent_aihawk) and [ApplyPilot](https://github.com/ibarrajo/ApplyPilot), are built for **volume**: discover many jobs, tailor, and submit automatically. This skill is built for **accuracy**: fewer, better applications, each one checked by you.

| | Auto-apply bots | This skill |
| --- | --- | --- |
| Goal | Apply to as many jobs as possible | Get each application right |
| Final submit | Automatic | Always you |
| Eligibility (sponsorship, graduation window, closed postings) | Usually not checked | Checked first; stops if you don't qualify |
| Resume tailoring | Rewritten to match the job | Only from facts you wrote down |
| Setup | Separate app, API keys, config | One `SKILL.md` inside the agent you already use |
| License | Varies (AGPL, custom) | MIT |

**Choose this skill if** you apply to a focused list of roles where mistakes are costly: research internships, PhD roles, positions with visa questions, or employers that limit how many applications you can send.

**Choose an auto-apply bot if** you need to send hundreds of applications and accept less control over each one.

Trade-offs to know about:
- It is slower per application, because you review each form.
- It doesn't crawl job boards on a schedule; you ask it to search.
- It needs an agent with a browser tool.

## Quick start

**1. Install the skill**

```bash
# Claude Code
git clone https://github.com/jiamingzhang36/job-application-skill.git ~/.claude/skills/job-application

# Codex
git clone https://github.com/jiamingzhang36/job-application-skill.git ~/.codex/skills/job-application
```

**2. Create your workspace and profile**

```bash
mkdir -p ~/Applications
cp ~/.claude/skills/job-application/templates/profile.example.md ~/Applications/profile.md
```

Fill in `profile.md` once. It holds your contact details, graduation date, work authorization answers, standing answers ("how did you hear about us"), self-ID choices, and the paths to your resume PDFs and facts file.

**3. Talk to your agent from that folder**

```
> Apply to this: https://job-boards.greenhouse.io/acme/jobs/123
> Find PhD data science internships at banks that are still open and that I'm eligible for
> I submitted it
> Got a rejection from Acme for req 123
```

### Requirements

- An agent with a browser tool that can act in your own browser session (for example Claude in Chrome).
- Python 3 with `openpyxl`, for the tracker.
- A LaTeX engine (`pdflatex`, `xelatex` or `tectonic`) and poppler (`pdftotext`, `pdfinfo`), for cover letters.

## What's inside

```
├── SKILL.md                      the workflow the agent follows
├── references/
│   ├── portals.md                public job APIs + form quirks: Greenhouse, Lever, Ashby,
│   │                             Oracle HCM, Workday, Airtable, ...
│   ├── cover-letter.md           how letters are written and checked
│   └── tracker.md                tracker columns and safe-editing rules
├── templates/
│   ├── profile.example.md        your answers to the questions every form asks
│   ├── cover-letter.tex          one-page LaTeX letter
│   └── tracker_template.xlsx     empty tracker (Excel table + status dropdown)
└── scripts/
    ├── render_cover_letter.py    plain text → escaped LaTeX → one-page PDF
    └── make_tracker_template.py  regenerates the tracker template
```

`references/portals.md` holds lessons from real application runs. Some examples:

- Some portals add a verification code after the submit button, and the application isn't complete until you enter it.
- Uploading a new resume to a later application can replace the default resume saved in your profile.
- Many employers cap how many roles you can apply to per season or per 30 days.

## FAQ

**Does it submit applications automatically?**
No, by design. It stops at the last screen before submission. You review everything and submit it yourself.

**Will it make up experience to match a job?**
No. Every resume line and every cover letter sentence must come from your facts file or your own words. It also keeps prototypes separate from finished work, and team results separate from your own contribution.

**Where does my data go?**
Your profile, resumes and tracker stay in your own folder. The repository's `.gitignore` blocks common personal files so you don't commit them by accident.

**Is it only for PhD students or the US?**
No. The workflow is general. The examples lean toward US internship forms (work authorization, voluntary self-ID) because that is where the skill was first used.

## Contributing

Issues and pull requests are welcome, especially new entries for `references/portals.md`: an applicant system's public job API, or a form behavior that trips agents up. Please don't include anyone's personal data in issues or examples.

## License

[MIT](LICENSE)

---

## 中文介绍

**贴一个岗位链接，AI 助手先帮你核对资格，再准备材料、填好申请表，最后由你检查并点提交。**

这是一个给 Claude Code、Codex 等 AI 助手用的求职申请 skill。

**解决什么问题：** 网申大多是重复劳动，而且容易踩坑。比如：
- 填了一个小时，才发现岗位不提供签证担保。
- 招聘网站上的岗位其实早就关了。
- 传错了简历版本。
- 点了提交就关页面，漏掉了最后的邮箱验证码，申请其实没交上。

**它会做的事：**
1. **核对：** 找到官网岗位，查学位、毕业时间、签证担保、地点、截止日期和投递次数上限。不符合就直接告诉你。
2. **准备：** 选简历或改写简历，按需写一页求职信，起草简答题。所有内容只来自你自己写的经历。
3. **预填：** 在你自己的浏览器里填表、上传文件，逐页核对。
4. **记录：** 你确认提交后，再更新投递追踪表。改之前先备份，改完逐格比对。

**它不会做的事：** 点最终提交、编造经历、输入密码或验证码、替你同意条款或签名。

**和其他开源项目的区别：** AIHawk、ApplyPilot 这类工具主打全自动海投，这个 skill 主打精投加人工把关。它先查资格，比如签证担保、毕业时间、岗位是否已关闭，只用你自己写的经历，最终由你本人提交。它适合投研究型实习、PhD 岗位、涉及签证问题或限制投递次数的岗位，不适合一天投几百份。

**安装：** 用上面的 `git clone` 命令装到 `~/.claude/skills/` 或 `~/.codex/skills/` 下。然后把 `templates/profile.example.md` 复制到你自己的工作目录，改名为 `profile.md` 并填好。个人信息只存在你本地的这个文件里，不会进仓库。
