# Secret-Scanner Edge-Case Repository

Permanent synthetic integration corpus for CyArt Secret-Scanner. **Every credential-shaped value is fabricated test data**, cannot authenticate, uses reserved `example.invalid` domains, and requires no network access. See `SCENARIO_MANIFEST.md` for stable scenario IDs and expected behavior.

The corpus contains source and configuration formats plus real local Git history for introductions, rotations, deletion, rename, merge, a non-main branch and a historical tag. The scanner currently falls back to plain-text line scanning for these files; extensions do not imply structured parsing.

The committed user rule pack lives under `.secret-scanner/user-xdg/secret-scanner/rules/` so normal scanning skips its policy text. Set `XDG_CONFIG_HOME="$PWD/.secret-scanner/user-xdg"` to test user/project precedence. Invalid packs under `rule-fixtures/invalid/` are inert; activate one at a time by copying it into `.secret-scanner/rules/`, scan, then remove it.

No scanner code is vendored, no remote is configured, and the repository makes no external requests.
