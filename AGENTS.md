Read PROGRESS.md, ROADMAP.md and DECISIONS.md and check git status and branch first.
Public repository. No secrets, internal data, paid services, automatic deployment or merging. Use feature branches and PRs.
Read pinned Anatomy SKILL.md and applicable references before rendering. Preserve source, IDs, assumptions, classification, citations and upstream license. Never substitute imitation geometry or fabricate data. Run bash test.sh, review images and record failures and untested applications.

## Git workflow
- Default to one working branch and one pull request per development phase. Check open PRs and remote branch tips before starting. Reuse the active phase branch for figure revisions, new benchmarks, scripts and documentation.
- Commit each completed task separately and push it to the existing branch. Do not open a stacked PR for routine iterations.
- Start a separate branch only for a new phase or genuinely independent work such as a risky renderer experiment, major redesign or parallel development. Record the reason in DECISIONS.md.
- Leave merging to the owner unless explicitly instructed. Keep main stable.
