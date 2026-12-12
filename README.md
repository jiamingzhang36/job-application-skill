# Job Application Skill

Paste a job posting into Codex or Claude Code. The skill checks the official listing, prepares your materials, and prefills the application for you to review and submit.

Free and open source. No extra service or API key beyond the agent you already use.

[Quick start](#quick-start) · [What it covers](#what-it-covers) · [中文](#中文说明) · [MIT license](LICENSE)

## What it covers

| Step | What the skill does |
| --- | --- |
| Check the posting | Verifies the requisition, deadline, location, eligibility, work authorization wording, and required files. |
| Prepare materials | Chooses a resume or saves a tailored copy, drafts required letters and form answers, and checks requested supporting files. |
| Prepare the application | Prefills the employer form in your browser or drafts an email with the exact attachments. You submit web applications and approve any email send. |
| Track the result | Records confirmed submissions and later updates such as assessments, interviews, and rejections. |

Browser interaction requires an agent with browser access. Without it, the skill can still prepare the files and a reviewable answer list. Email sending requires an available email connector and your approval of the reviewed message.

## Quick start

Choose one install location. If you already have a skill with the same name, keep that folder and test this copy in a separate workspace.

```sh
# Codex
skill_dir="$HOME/.agents/skills/job-application"

# Claude Code users use this line instead
# skill_dir="$HOME/.claude/skills/job-application"

mkdir -p "$(dirname "$skill_dir")" "$HOME/Applications"
git clone https://github.com/jiamingzhang36/job-application-skill.git "$skill_dir"
cp -n "$skill_dir/templates/profile.example.md" "$HOME/Applications/profile.md"
cp -n "$skill_dir/templates/tracker_template.xlsx" "$HOME/Applications/tracker.xlsx"
cd "$HOME/Applications"
cp -n "$skill_dir/.gitignore" .gitignore
```

Edit `profile.md` with your own answers and the paths to your resume and facts file. If this workspace already has a `.gitignore`, merge the private-file patterns into it. Open the workspace in your agent and start a new session if the skill does not appear. See the [Codex skill guide](https://learn.chatgpt.com/docs/build-skills) and [Claude Code skill guide](https://code.claude.com/docs/en/skills).

Try one of these prompts:

- “Use the job-application skill for this posting. Tailor a copy of my resume and stop at the review page.”
- “I submitted Acme requisition 12345 today. Update my tracker.”
- “Acme declined requisition 12345. Record the result and keep the original submission date.”

Example handoff for a fictional role:

> **Acme · Research Intern (12345)**
>
> The posting asks for a resume and transcript. The tailored resume and approved transcript are visible on the review page. The graduation month needs your confirmation. Your application is still a draft.

## Optional tools

- **PDF cover letters.** The included renderer uses Python 3.10+ and a LaTeX engine. Use Poppler’s `pdfinfo` and `pdftotext` to check the output.
- **Excel tracking.** Copy the blank workbook, use your own tracker, or regenerate the template with `python3 "$skill_dir/scripts/make_tracker_template.py"` (requires `openpyxl`; `skill_dir` is set in the quick start).

## Privacy and contributions

Keep real profiles, application materials, receipts, and trackers in your private workspace. Your agent reads the files you allow it to access, and employers receive the information entered or uploaded to their forms. Review your agent’s own data settings before sharing personal documents. Use synthetic data in bug reports and examples.

Report portal issues with the field label, observed behavior, and a sanitized example. Links to the main references are available in [SKILL.md](SKILL.md).

## 中文说明

免费开源。除了你已经在用的 AI 助手，不需要其他服务或 API 密钥。

把岗位链接发给 Codex 或 Claude Code。助手会核对官网岗位和资格、准备简历和求职信、预填表单，并在你确认投递后更新追踪表。网页申请由你审核并提交。官方允许邮件投递时，助手先给你核对收件人、正文和附件。

按上面的命令安装，然后在自己的申请工作区填写 `profile.md`。个人资料、成绩单和投递记录放在私有工作区。浏览器和邮箱能力取决于你使用的客户端。
