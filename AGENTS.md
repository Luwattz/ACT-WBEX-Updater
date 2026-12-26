# ACT WBEX Updater

- This is an independent Windows updater, not an ACT plugin or a WBEX compiler.
- Product metadata belongs to Intelligent Efficiency Team. Keep version metadata,
  pyproject.toml, changelog and release tag consistent.
- Runtime dependencies must remain standard-library only; do not import another
  project or compile/run plugin scripts during inspection or update.
- Preserve backups/rollback, GUID isolation, path validation and v241-first defaults.
- Keep theme changes responsive, interruptible and compatible with reduced motion.
- After runtime changes run `python -m unittest discover -s tests -p 'test_*.py'`.
- Build both layouts, verify EXE metadata and run each EXE's `--self-check` before release.
- Keep generated executables, credentials, personal paths and plugin packages out of Git.

## UI changes

Before developing or changing any window or page, read DESIGN.md and follow
[the desktop UI skill](.agents/skills/wbex-desktop-ui/SKILL.md) for Tk changes.
Render the actual UI, inspect screenshots, fix defects and repeat the checks.
For the companion website (a separate checkout, sometimes at build/website),
read its own AGENTS.md, DESIGN.md and website UI skill before editing. Review
desktop, tablet and mobile browser renders. Run both workflows for shared changes.
