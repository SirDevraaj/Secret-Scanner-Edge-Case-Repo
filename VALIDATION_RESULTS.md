# Validation Results

Validated with CyArt Secret-Scanner 0.2.0 from the inspected source checkout. All fixture data and Git operations stayed local; no network calls were made.

## Exact scan commands

Run from the Secret-Scanner source checkout with the fixture user-rule location selected as XDG config:

```sh
env PYTHONPATH=/home/dev/Projects/CyArt/Git-Repository-Secret-Scanner XDG_CONFIG_HOME=/tmp/Secret-Scanner-Edge-Case-Repo/.secret-scanner/user-xdg python -m secret_scanner scan /tmp/Secret-Scanner-Edge-Case-Repo --no-history --verbose --json /tmp/cyart-edge-reports/working.json
env PYTHONPATH=/home/dev/Projects/CyArt/Git-Repository-Secret-Scanner XDG_CONFIG_HOME=/tmp/Secret-Scanner-Edge-Case-Repo/.secret-scanner/user-xdg python -m secret_scanner scan /tmp/Secret-Scanner-Edge-Case-Repo --history-only --verbose --json /tmp/cyart-edge-reports/history.json
env PYTHONPATH=/home/dev/Projects/CyArt/Git-Repository-Secret-Scanner XDG_CONFIG_HOME=/tmp/Secret-Scanner-Edge-Case-Repo/.secret-scanner/user-xdg python -m secret_scanner scan /tmp/Secret-Scanner-Edge-Case-Repo --history --verbose --json /tmp/cyart-edge-reports/full.json
env PYTHONPATH=/home/dev/Projects/CyArt/Git-Repository-Secret-Scanner XDG_CONFIG_HOME=/tmp/Secret-Scanner-Edge-Case-Repo/.secret-scanner/user-xdg python -m secret_scanner scan /tmp/Secret-Scanner-Edge-Case-Repo --no-history --verbose --json /tmp/cyart-edge-reports/staged.json
```

For the staged run, a synthetic assignment was staged while the working file was reset to its placeholder. `git restore --staged --worktree -- credentials/staged-probe.env` restored the clean baseline immediately after scanning.

## CLI results

| Mode | Exit | Findings | Status breakdown | Severity breakdown |
|---|---:|---:|---|---|
| Working tree and index (`--no-history`) | 0 | 86 | 86 active | 56 critical, 11 high, 19 medium |
| History only (`--history-only`) | 0 | 96 | 96 history-only | 65 critical, 13 high, 18 medium |
| Combined (`--history`) | 0 | 96 | 86 both, 10 history-only | 64 critical, 13 high, 19 medium |
| Staged probe (`--no-history`) | 0 | 87 | 86 active, 1 staged | 57 critical, 11 high, 19 medium |

All final CLI modes completed with `status: complete` and zero operational warnings. The combined scan deduplicated current findings against history. The staged-only value was reported with `source: staged` and `status: staged`.

Final scan statistics: 93 working-tree files considered; one binary and one over-limit file skipped. The history and full runs scanned all local refs; detailed blob and regex counters are in the generated JSON reports.

## Scenario comparison

The manifest contains 130 scenarios. Current comparison: 77 of 81 expected detections were observed, four expected detections were missed, 16 of 35 expected non-detections produced findings, and 19 expected non-detections stayed clean. Two conditional cases matched incidentally through text scanning. Three unsupported cases are not counted as passes. All nine malformed YAML/configuration cases returned CLI exit code 2 as expected.

The expected-versus-actual result for each scenario is in the last column of `SCENARIO_MANIFEST.md`.

## YAML loader checks

Each invalid fixture was copied into the active project rule directory one at a time, or used temporarily as the project config, then removed or restored. Syntax errors, missing required fields, invalid severity, invalid confidence, invalid regex, duplicate IDs within one pack, duplicate IDs across packs, unsafe nested repetition, and malformed project config each returned exit code 2. No invalid fixture remains active.

## Weaknesses observed

- The synthetic database URL at `.env:2` was missed. No database-URL signature exists, and the entropy candidate is filtered in URL context.
- Typed Rust and TypeScript assignments and the Terraform variable default were missed. The scanner does not parse these language constructs.
- A fabricated credential-shaped documentation snippet was reported as a critical API-key finding. Comments and documentation have no contextual suppression.
- Entropy produced false positives for a non-secret nonce, public base64 content, a public client identifier, and 12 path fragments inside the scenario manifest (15 high-entropy findings total).
- The scanner redacted portions of some reported file paths after treating path text as a secret or entropy candidate, making affected locations harder to identify.
- The URL-query assignment was detected, but its reported capture retained a closing quote.
- Multiline key/value joining, structured parser behavior, notebook extraction and archive expansion are unsupported. The notebook matched incidentally through plain-text lines; the split-line case had no finding.
- Rule allowlists are validated as metadata but not applied; the value listed in an allowlist was still reported.
- `.gitignore` patterns are not applied. The force-tracked fixture matching an ignore pattern was scanned, while built-in skip directories were skipped.

## Reports and safety

The inspected CLI implements console and JSON output only. SARIF, HTML and CSV are unsupported. JSON and console values are redacted. The generated JSON reports are under `/tmp/cyart-edge-reports/`.

## Repository integrity

The test repository is a local Git repository with 24 commits, 3 local branches, 1 tag, and no remote. Its `main` working tree is clean after each staged probe. The original Secret-Scanner checkout was not edited by this task; pre-existing user changes observed before construction remain untouched.
