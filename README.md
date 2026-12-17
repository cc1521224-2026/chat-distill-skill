# chat-distill

**A manual-only, portable Agent Skill for project memory and cross-window handoff.**

chat-distill lets the user decide when the AI reads, saves, archives, or exports project records. It does not automatically start, save at milestones, or export at session end.

## Main capabilities

| Mode | Purpose |
|---|---|
| Bootstrap | Initialize project record files |
| Resume | Restore project state when explicitly requested |
| Save | Save key decisions and progress from the current window |
| Handoff | Prepare a concrete task for another agent |
| Retrieve | Find a historical decision |
| Archive | Organize and index existing records |
| Export | Generate a self-contained `HANDOFF_EXPORT.md` for another AI window |
| Save + Export | Save current work and generate the portable handoff document |

## Important: manual invocation only

After installation, the skill waits for the user's explicit request.

It must **not**:
- run automatically at the beginning of a new session;
- automatically read project records;
- save every conversation or milestone;
- automatically export at session end;
- modify project files during ordinary Q&A.

Use the prompts below when you want an operation performed.

## Natural-language invocation guide

### 1. Initialize a project

```text
请调用 chat-distill Bootstrap，初始化当前项目的记录体系。
先检查已有文件，不覆盖任何已有内容。
不要编造项目目标、计划或完成状态。
```

Creates missing `chat_notes.md`, `HANDOFF.md`, and `chat_archive/INDEX.md`.

### 2. Resume a project

```text
请调用 chat-distill Resume。
读取项目总览和交接文件，按需查询历史记录，
核对实际文件状态，告诉我当前进度和下一步。
先不要执行新的修改操作。
```

This mode reads records only after the user requests it. It does not automatically start when a new chat opens.

### 3. Save this window's key records

```text
请调用 chat-distill Save，整理并保存本窗口的关键记录。

记录已完成且有证据的操作、已确认决策、否决方案及原因、
重要约束、关键文件路径和下一步任务。
区分事实、已确认决策、待验证假设和未完成事项。
不要保存完整聊天记录。
完成后检查文件并报告路径。
```

### 4. Prepare an execution handoff

```text
请调用 chat-distill Handoff。
根据已经确认的方案，生成 current_step.md，
写清目标、前置条件、输入文件、参数、执行步骤、
禁止事项、验收标准和结果回传要求。
不要把尚未验证的内容标记为已完成。
```

### 5. Retrieve historical decisions

```text
请调用 chat-distill Retrieve，
查找历史记录中关于 [主题] 的最终决策、原因、
被否决的方案及其原因，并判断这些决策目前是否仍有效。
只读取相关历史文件，不要遍历全部归档。
```

### 6. Archive and compact records

```text
请调用 chat-distill Archive。
检查当前总览和历史索引，将已经有完整归档的旧记录
从近期摘要中移出，更新索引。
不得删除历史记录，不得静默改写过去的决策。
```

### 7. Export a document for another AI window

```text
请调用 chat-distill Export，生成 HANDOFF_EXPORT.md。

文档应自包含，包含项目目标、当前进度、已完成且已验证的工作、
关键决策、否决方案及原因、约束、未解决问题、下一步任务、
相关文件路径，以及供新 AI 使用的启动指令。

不要复制完整聊天记录。检查文档是否成功写入。
```

### 8. Recommended: Save + Export before switching windows

```text
请调用 chat-distill，执行 Save + Export。

先保存本窗口的关键记录，再生成独立的 HANDOFF_EXPORT.md。
确保新 AI 窗口仅凭该文档就能理解项目背景、当前状态、
关键决策和下一步任务。

列出交接文档路径，并说明还需要上传哪些代码、数据或其他文件。
不要自动执行其他任务。
```
### 9. Recommended: new windows
```text
请完整读取我上传的 HANDOFF_EXPORT.md。

恢复项目背景、当前进度、关键决策和约束。
先告诉我你对项目的理解，以及下一步应该做什么。

不要重复已经完成的工作。
如果缺少必要的代码、数据或其他文件，
请明确告诉我需要补充哪些文件。
```
## Repository layout

```text
chat-distill/
├── SKILL.md
├── README.md
├── LICENSE
├── templates/
│   ├── chat_notes.md
│   ├── HANDOFF.md
│   ├── HANDOFF_EXPORT.md
│   ├── current_step.md
│   ├── step_result.md
│   ├── archive-index.md
│   └── session-record.md
└── scripts/
    ├── init_project.py
    └── validate_project.py
```

## Install

This is a standard `SKILL.md`-based skill. Copy or clone the entire `chat-distill` folder into the skill directory supported by your AI tool. Keep `SKILL.md` directly inside the skill folder.

Generic Git clone:

```bash
git clone https://github.com/<OWNER>/chat-distill.git <SKILL_DIR>/chat-distill
```

Replace `<OWNER>` with the GitHub account or organization and `<SKILL_DIR>` with the skill directory documented by your AI client.

Common locations may include:
- Claude Code: `~/.claude/skills/chat-distill`
- Codex: a supported user-level or project-level Agent Skills directory
- OpenCode: a supported global or project-level skills directory
- Gemini CLI: its supported user or workspace skill installation path

Paths and install commands can change by client version. Follow the current official documentation for the target AI tool. Installing the skill does not make it run automatically.

## Initialize project files

After installation, open the target project and explicitly ask for Bootstrap, or run:

```bash
python scripts/init_project.py /path/to/project
```

Windows PowerShell:

```powershell
py .\scripts\init_project.py "D:\work\my-project"
```

The initializer creates only missing files and never overwrites existing project records.

## Project record files

The skill writes records into the **project directory**, not its installation directory:

```text
your-project/
├── chat_notes.md
├── HANDOFF.md
├── HANDOFF_EXPORT.md       # only after explicit Export
├── current_step.md         # only when explicitly handing off a task
├── step_result.md
└── chat_archive/
    ├── INDEX.md
    ├── sessions/YYYY/MM/
    └── execution/YYYY/MM/
```

`HANDOFF_EXPORT.md` is designed to be uploaded to another AI window. It summarizes the information needed to continue, but it does not embed source code, datasets, model weights, or other large project files. Upload those separately if the next task requires them.

## Validate

```bash
python scripts/validate_project.py /path/to/project
```

Windows PowerShell:

```powershell
py .\scripts\validate_project.py "D:\work\my-project"
```

The validator checks required files, archive structure, and configured line limits. It cannot prove that recorded claims are factually correct.

## Upload this repository to GitHub

### Option A — GitHub website

1. Download and extract the repository ZIP.
2. Sign in to GitHub.
3. Select **New repository**.
4. Enter `chat-distill` as the repository name.
5. Choose Public or Private.
6. Do not initialize another README or license; these are already included.
7. Create the repository.
8. Open the empty repository and select **Add file → Upload files**.
9. Open the extracted `chat-distill` folder on your computer.
10. Select and upload the contents inside that folder, including `SKILL.md`, `README.md`, `LICENSE`, `templates/`, and `scripts/`. Do not upload an extra enclosing folder that creates `chat-distill/chat-distill/`.
11. Enter a commit message such as `Add chat-distill v1.2.0`.
12. Select **Commit changes**.

### Option B — Git command line

Run these commands from the extracted repository folder:

```bash
git init
git add .
git commit -m "Initial release v1.2.0"
git branch -M main
git remote add origin https://github.com/<OWNER>/chat-distill.git
git push -u origin main
```

Replace `<OWNER>` with your GitHub username or organization.

## Limitations

- This is a file-based skill, not a background memory service.
- It only operates when explicitly requested by the user.
- Skill discovery and invocation syntax vary by AI product and version.
- Exported paths do not make local files accessible to another AI window. Upload or connect essential files separately.
- Concurrent agents can overwrite shared files; serialize writes or use version control.
- Historical notes are not proof of execution.

## License

MIT. See [LICENSE](LICENSE).
