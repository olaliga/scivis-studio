Read PROGRESS.md, ROADMAP.md and DECISIONS.md and check git status and branch first.
Public repository. No secrets, internal data, paid services, automatic deployment or merging. Use feature branches and PRs.
Read pinned Anatomy SKILL.md and applicable references before rendering. Preserve source, IDs, assumptions, classification, citations and upstream license. Never substitute imitation geometry or fabricate data. Run bash test.sh, review images and record failures and untested applications.

## Git workflow
- Default to one working branch and one pull request per development phase. Check open PRs and remote branch tips before starting. Reuse the active phase branch for figure revisions, new benchmarks, scripts and documentation.
- Commit each completed task separately and push it to the existing branch. Do not open a stacked PR for routine iterations.
- Start a separate branch only for a new phase or genuinely independent work such as a risky renderer experiment, major redesign or parallel development. Record the reason in DECISIONS.md.
- Leave merging to the owner unless explicitly instructed. Keep main stable.

## Product and research handoff

- Start with ROADMAP.md, BACKLOG.md and the current PR state. For an unqualified "next P0", take the current next task in ROADMAP.md if it is still actionable. Refer to docs/product/PRD.md for release criteria. Preserve SCV IDs in commits and handoffs. Use one agent by default, even when multiple workstreams are ready.
- For product changes, state the user-visible result and acceptance evidence before implementing. Keep original sources and backward compatibility. Test in a disposable copy when generated files might overwrite user edits. Update BACKLOG.md and PROGRESS.md with evidence and the next step. Do not mark user acceptance based on automated checks.
- For a new illustration, use .agents/skills/scivis-studio/SKILL.md. Keep exploratory work under drafts/ (ignored locally, not a confidentiality guarantee). Never publish draft data by default. Record classification, assumptions, rights and limits. Stop automated repair after two attempts and report the remaining issue.
- For research, read benchmarks/README.md. Freeze the input, preserve failed trials, record tool versions and cost uncertainty. Do not import third-party assets or activate a paid provider without approval. A prototype cannot silently replace the default renderer.
- Report Passed, Failed, Blocked or Not Tested separately for the relevant checks. Attach output paths, unresolved risks and the next actionable SCV item. Keep personal inputs, raw credentials and internal notes out of public commits.
