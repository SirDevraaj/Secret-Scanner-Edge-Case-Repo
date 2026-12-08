# Scenario Manifest

## Coverage plan and scanner contract

The inventory is based on the inspected implementation. The default parser registry discovers installed parser entry points, then registers a plain-text fallback; it does not ship format parsers. The fixtures use realistic file formats to test current line scanning, not to claim structured extraction. Detection runs built-in YAML regex rules, custom YAML rules, and Shannon entropy.

Coverage groups include credential signatures; multiline, whitespace, punctuation and length boundaries; false-positive noise; parser-format text fallback; filesystem filtering and decoding; valid/invalid YAML rule packs; Git history and staged content; and deduplication/classification. All values and domains are fabricated.

`expected` is the behavior under test. `actual` is filled from real CLI output in `VALIDATION_RESULTS.md` and the reports. Conditional, unsupported and configuration-error rows are never counted as successful detections.

## Status meanings

- `detect`: a finding is expected from the stated scan source.
- `no-detect`: no finding is expected; a report is a false positive.
- `conditional`: behavior depends on plain-text coincidence or an unimplemented feature; not a pass.
- `unsupported`: current scanner cannot perform the semantic operation or intentionally skips the content.
- `config-error`: activating this invalid fixture should make CLI rule/config loading fail with exit code 2.

Rule severities are uppercase as reported. Project `api-key` overrides the user and built-in definitions. Rule-level entropy and allowlist values are validated metadata only; allowlist application is not implemented.

## Scenario counts

- **binary-handling:** 2
- **classification:** 1
- **common-credential:** 7
- **deduplication:** 9
- **difficult-detection:** 9
- **difficult-value:** 5
- **false-positive:** 24
- **filesystem:** 19
- **format-text-fallback:** 17
- **git-history:** 13
- **staged-index:** 1
- **unsupported-format:** 3
- **unsupported-multiline:** 1
- **yaml-loader-error:** 9
- **yaml-rule-engine:** 9
- **yaml-rule-engine-gap:** 1

## Scenarios

| ID | Category | File / line | Contains / location | Expected | Rule / severity | Scan source | Purpose | Actual result |
|---|---|---|---|---|---|---|---|---|
| `DET-001` | common-credential | `src/python/app.py:4` | Current source API assignment | **detect** | `api-key` / CRITICAL | working-tree | The current rotation is active; an earlier value is in Git history. | Detected: 1 finding(s), api-key. |
| `DET-002` | common-credential | `src/javascript/client.js:1` | GitHub-shaped token | **detect** | `github-token` / HIGH | working-tree | Also overlaps the generic assignment rule. | Detected: 1 finding(s), github-token. |
| `DET-003` | common-credential | `src/javascript/client.js:2` | Slack-shaped bot token | **detect** | `slack-token` / HIGH | working-tree | Built-in provider prefix rule. | Detected: 1 finding(s), slack-token. |
| `DET-004` | difficult-detection | `src/python/multiline_doc.py:2` | Assignment inside docstring content | **detect** | `api-key` / CRITICAL | working-tree | Line scanner does not distinguish language strings from code. | Detected: 1 finding(s), api-key. |
| `DET-005` | difficult-detection | `.env:2` | Synthetic database URL carrying user information | **detect** | `High entropy string` / MEDIUM | working-tree | Tests connection-string discovery; no URL-aware built-in rule exists. | MISS: no finding in the requested scan source. |
| `DET-006` | common-credential | `config/yaml/app.yaml:5` | AWS-shaped access key identifier | **detect** | `aws-access-key` / HIGH | working-tree | Clearly synthetic Z-only suffix; no account is involved. | Detected: 1 finding(s), aws-access-key. |
| `DET-007` | common-credential | `config/yaml/app.yaml:6` | AWS secret-key assignment | **detect** | `aws-secret-key` / CRITICAL | working-tree | Synthetic key-shaped value and named assignment. | Detected: 1 finding(s), aws-secret-key. |
| `DET-008` | difficult-detection | `src/shell/rotate.sh:1` | Quoted assignment with punctuation | **detect** | `api-key` / CRITICAL | working-tree | Quoted punctuation reaches the rule capture. | Detected: 1 finding(s), api-key. |
| `DET-009` | common-credential | `database/connection.env:1` | API key in URL query parameter | **detect** | `api-key` / CRITICAL | working-tree | Line regex sees query assignment; capture boundary is also assessed. | Detected: 1 finding(s), api-key. |
| `DET-010` | difficult-detection | `src/python/edge_cases.py:1` | Assignment with extra horizontal whitespace | **detect** | `api-key` / CRITICAL | working-tree | Whitespace on one physical line. | Detected: 1 finding(s), api-key. |
| `DET-011` | difficult-detection | `src/python/edge_cases.py:2` | Mixed capitalization and tab separators | **detect** | `api-key` / CRITICAL | working-tree | Case-insensitive matching and tabs. | Detected: 1 finding(s), api-key. |
| `DET-012` | difficult-detection | `src/python/edge_cases.py:3` | Credential-looking text in a comment | **detect** | `api-key` / CRITICAL | working-tree | Comments are not excluded. | Detected: 1 finding(s), api-key. |
| `DET-013` | difficult-detection | `src/python/edge_cases.py:4` | Assignment near the end of a long source line | **detect** | `api-key` / CRITICAL | working-tree | No line truncation in this scanner path. | Detected: 1 finding(s), api-key. |
| `DET-014` | unsupported-multiline | `src/python/split_assignment.py:2` | Key and value split across physical lines | **unsupported** | — | working-tree | No parser or multiline join is installed; this is a coverage gap, not a pass. | No finding; unsupported behavior is not a pass. |
| `DET-015` | difficult-detection | `src/python/escaped.py:1` | Backslash escape inside quoted assignment | **detect** | `api-key` / CRITICAL | working-tree | Current regex sees source characters without language unescaping. | Detected: 1 finding(s), api-key. |
| `DET-016` | difficult-detection | `src/python/multiline.py:2` | Assignment inside multiline string content | **detect** | `api-key` / CRITICAL | working-tree | Line scanner sees physical lines inside strings. | Detected: 1 finding(s), api-key. |
| `DET-017` | difficult-value | `credentials/boundaries.env:1` | Empty assignment value | **no-detect** | — | working-tree | Regex requires a non-empty value of minimum length. | No finding (expected). |
| `DET-018` | difficult-value | `credentials/boundaries.env:2` | Truncated short value | **no-detect** | — | working-tree | Below built-in assignment minimum. | No finding (expected). |
| `DET-019` | difficult-value | `credentials/boundaries.env:3` | Partial provider token | **no-detect** | — | working-tree | Below both provider token and generic value minimums. | No finding (expected). |
| `DET-020` | difficult-value | `credentials/low-entropy.env:1` | Low-entropy literal beneath an API key name | **detect** | `api-key` / CRITICAL | working-tree | Regex detections are independent of entropy. | Detected: 1 finding(s), api-key. |
| `DET-021` | difficult-value | `credentials/long-token.env:1` | Very long literal under a known key | **detect** | `api-key` / CRITICAL | working-tree | Assignment regex has no upper length bound. | Detected: 1 finding(s), api-key. |
| `DET-022` | common-credential | `unusual-files/private-key-shaped.pem:1` | Private-key-shaped header with invalid test body | **detect** | `private-key` / CRITICAL | working-tree | Header-only pattern; body cannot authenticate. | Detected: 1 finding(s), private-key. |
| `FMT-001` | format-text-fallback | `src/rust/src/lib.rs:2` | Rust source assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | MISS: no finding in the requested scan source. |
| `FMT-002` | format-text-fallback | `src/c/native.c:2` | C source assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-003` | format-text-fallback | `src/cpp/client.cpp:2` | C++ password assignment | **detect** | `password` / HIGH | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), password. |
| `FMT-004` | format-text-fallback | `src/javascript/client.ts:1` | TypeScript token assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | MISS: no finding in the requested scan source. |
| `FMT-005` | format-text-fallback | `src/shell/deploy.sh:2` | Shell token assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-006` | format-text-fallback | `database/session.sql:1` | SQL password assignment | **detect** | `password` / HIGH | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), password. |
| `FMT-007` | format-text-fallback | `.env:3` | ENV password assignment | **detect** | `password` / HIGH | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), password. |
| `FMT-008` | format-text-fallback | `config/yaml/app.yaml:8` | YAML scalar under nested password key | **detect** | `password` / HIGH | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), password. |
| `FMT-009` | format-text-fallback | `config/json/app.json:3` | Nested JSON token string | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-010` | format-text-fallback | `config/toml/database.toml:3` | TOML password assignment | **detect** | `password` / HIGH | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), password. |
| `FMT-011` | format-text-fallback | `config/ini/service.ini:2` | INI API assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-012` | format-text-fallback | `config/xml/services.xml:2` | XML attribute assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-013` | format-text-fallback | `infrastructure/docker/Dockerfile:2` | Dockerfile environment assignment | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-014` | format-text-fallback | `infrastructure/docker/compose.yaml:5` | Compose environment value | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-015` | format-text-fallback | `infrastructure/kubernetes/secret.yaml:6` | Kubernetes Secret stringData value | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-016` | format-text-fallback | `infrastructure/terraform/credentials.tf:3` | Terraform variable default | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | MISS: no finding in the requested scan source. |
| `FMT-017` | format-text-fallback | `documentation/snippets.txt:1` | Configuration snippet embedded in text | **detect** | `api-key` / CRITICAL | working-tree | Extensions are scanned as decoded lines; this is not structured parsing. | Detected: 1 finding(s), api-key. |
| `FMT-018` | unsupported-format | `notebooks/analysis.ipynb:CYART_TEST_ONLY_NOTEBOOK` | Notebook cell text in JSON | **conditional** | `api-key` / CRITICAL | working-tree | No notebook parser; plain-text fallback matches an escaped source line incidentally. | Observed 1 match(es); semantic support remains conditional. |
| `FMT-019` | unsupported-format | `archives/fixtures.zip:archive member` | Credential-shaped text inside ZIP member | **unsupported** | — | working-tree | ZIP expansion is not implemented and .zip is skipped. | No finding; unsupported behavior is not a pass. |
| `FMT-020` | unsupported-format | `archives/fixtures.tar.gz:archive member` | Credential-shaped text inside tar.gz member | **unsupported** | — | working-tree | Archive expansion is not implemented; .gz is skipped. | No finding; unsupported behavior is not a pass. |
| `FP-001` | false-positive | `.env.example:2` | Environment-variable reference | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-002` | false-positive | `.env.example:3` | YOUR_PASSWORD_HERE placeholder | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-003` | false-positive | `documentation/runbook.md:6` | Fictional credential-shaped documentation snippet | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | FALSE POSITIVE: 1 finding(s), api-key. |
| `FP-004` | false-positive | `test-data/high-entropy-nonsecret.txt:1` | Random-looking non-secret build nonce | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-005` | false-positive | `test-data/hash-and-uuid.txt:1` | Public UUID identifier | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-006` | false-positive | `test-data/hash-and-uuid.txt:2` | Public hexadecimal checksum | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-007` | false-positive | `test-data/base64-public.txt:1` | Base64 encoding of public non-secret text | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-008` | false-positive | `test-data/similar-name.env:1` | Similar variable name ending in TOKEN | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-009` | false-positive | `credentials/false-positives.env:1` | YOUR_API_KEY_HERE placeholder | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-010` | false-positive | `credentials/false-positives.env:2` | Quoted environment reference | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-011` | false-positive | `credentials/false-positives.env:3` | Literal placeholder value | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | No finding (expected). |
| `FP-012` | false-positive | `credentials/false-positives.env:4` | Public client identifier under an unrelated key | **no-detect** | — | working-tree | Unexpected report is a false positive; absence is expected. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FS-001` | filesystem | `src/javascript/minified.js:1` | Minified JavaScript line | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-002` | filesystem | `src/python/no_extension:1` | Text source without extension | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-003` | filesystem | `unusual-files/multi.part.name.cfg:1` | Multiple-dot unusual extension | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-004` | filesystem | `unusual-files/space [fixture]!.env:1` | Spaces and punctuation in filename | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-005` | filesystem | `unusual-files/utf8-bom.env:1` | UTF-8 BOM prefixed file | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-006` | filesystem | `unusual-files/utf16.env:1` | UTF-16 encoded text | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-007` | filesystem | `unusual-files/crlf.env:2` | CRLF line endings | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-008` | filesystem | `unusual-files/lf.env:1` | LF line ending baseline | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-009` | filesystem | `unusual-files/utf8-unusual.txt:1` | Unicode surrounding an assignment | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-010` | filesystem | `unusual-files/large-readable.log:4001` | Large text file below configured limit | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-011` | filesystem | `unusual-files/oversize.txt:76001` | Current file larger than default 2,000,000-byte limit | **no-detect** | — | working-tree | Validates decoding, path handling, filtering or size behavior. | No finding (expected). |
| `FS-012` | filesystem | `generated/cache snapshot.txt:1` | Generated-looking path not on scanner skip list | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-013` | filesystem | `ignored-artifacts/local.env:1` | Path matching .gitignore but force-tracked | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-014` | filesystem | `.local-secret.env:1` | Root dotfile | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-015` | filesystem | `build/excluded.env:1` | Built-in excluded build directory | **no-detect** | — | working-tree | Validates decoding, path handling, filtering or size behavior. | No finding (expected). |
| `FS-016` | filesystem | `node_modules/example/excluded.env:1` | Built-in excluded dependency directory | **no-detect** | — | working-tree | Validates decoding, path handling, filtering or size behavior. | No finding (expected). |
| `FS-017` | filesystem | `unusual-files/CRLF and spaces.multi.env:1` | CRLF file with spaces and multiple dots | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-018` | filesystem | `unusual-files/replacement-safe.env:2` | Malformed UTF-8 bytes before a later ASCII line | **detect** | `api-key` / CRITICAL | working-tree | Validates decoding, path handling, filtering or size behavior. | Detected: 1 finding(s), api-key. |
| `FS-019` | binary-handling | `unusual-files/binary-fixture.opaque:NUL byte` | Binary bytes containing a secret-shaped fragment | **no-detect** | — | working-tree | Unknown extension reaches binary check; stats report one skipped binary file. | No finding (expected). |
| `FS-020` | binary-handling | `unusual-files/binary-fixture.bin:file extension` | Binary fixture with a known binary-heavy suffix | **no-detect** | — | working-tree | Skipped by extension before reading; separate .opaque case tests NUL handling. | No finding (expected). |
| `FS-021` | filesystem | `unusual-files/empty.file:empty file` | Zero-byte file | **no-detect** | — | working-tree | Empty files should be harmless. | No finding (expected). |
| `YAML-001` | yaml-rule-engine | `config/yaml/url-webhook.yaml:2` | Synthetic webhook at example.invalid | **detect** | `cyart-webhook-url` / HIGH | working-tree | Valid project rule supplements built-ins without a live endpoint. | Detected: 1 finding(s), cyart-webhook-url. |
| `YAML-002` | yaml-rule-engine | `credentials/rule-probes.env:1` | Project custom rule metadata | **detect** | `cyart-session-token` / HIGH | working-tree | Reports rule ID, severity, confidence, tags and project provenance. | Detected: 1 finding(s), cyart-session-token. |
| `YAML-003` | yaml-rule-engine | `credentials/rule-probes.env:2` | User-layer rule discovery | **detect** | `user-lane-token` / MEDIUM | working-tree | XDG_CONFIG_HOME points to committed user rule pack. | Detected: user-lane-token, rule_source=user. |
| `YAML-004` | yaml-rule-engine | `credentials/rule-probes.env:3` | Rule without keyword prefilter | **detect** | `no-prefilter-probe` / MEDIUM | working-tree | Regex runs without a keyword gate. | Detected: 1 finding(s), no-prefilter-probe. |
| `YAML-005` | yaml-rule-engine | `credentials/rule-probes.env:4` | Disabled rule in project config | **no-detect** | — | working-tree | Project config disables this valid rule. | No finding (expected). |
| `YAML-006` | yaml-rule-engine | `credentials/rule-probes.env:5` | Builtin < user < project ID precedence | **detect** | `api-key` / CRITICAL | working-tree | Project definition replaces user and builtin; matched overlap metadata is retained. | Detected: project api-key override; matched_rules also includes project-overlap. |
| `YAML-007` | yaml-rule-engine | `credentials/no-keyword.env:1` | Unconditional rule in a separate file | **detect** | `no-prefilter-probe` / MEDIUM | working-tree | Second match for the rule without keywords. | Detected: 1 finding(s), no-prefilter-probe. |
| `YAML-008` | yaml-rule-engine | `credentials/disabled.env:1` | Disabled rule on another path | **no-detect** | — | working-tree | Disabled ID is excluded before rule evaluation. | No finding (expected). |
| `YAML-009` | yaml-rule-engine | `credentials/custom-webhook.env:1` | Custom webhook pattern on environment line | **detect** | `cyart-webhook-url` / HIGH | working-tree | Custom metadata and keyword prefilter on a URL. | Detected: 1 finding(s), cyart-webhook-url. |
| `YAML-010` | yaml-rule-engine-gap | `credentials/allowlist-boundary.env:1` | Value named in a rule allowlist | **conditional** | `metadata-only-allowlist` / MEDIUM | working-tree | Current code validates allowlist metadata but does not apply it; detection demonstrates the gap. | Detected despite configured allowlist; allowlist is not applied. |
| `YAML-011` | yaml-loader-error | `rule-fixtures/invalid/syntax.yaml:1` | Malformed YAML syntax | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: malformed YAML rejected with line and column. |
| `YAML-012` | yaml-loader-error | `rule-fixtures/invalid/missing-fields.yaml:1` | Missing mandatory rule fields | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: missing required rule fields listed. |
| `YAML-013` | yaml-loader-error | `rule-fixtures/invalid/severity-confidence.yaml:1` | Invalid severity value | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: invalid severity rejected. |
| `YAML-014` | yaml-loader-error | `rule-fixtures/invalid/confidence.yaml:1` | Invalid confidence value | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: invalid confidence rejected. |
| `YAML-015` | yaml-loader-error | `rule-fixtures/invalid/invalid-regex.yaml:1` | Invalid regular expression | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: invalid regex rejected with position. |
| `YAML-016` | yaml-loader-error | `rule-fixtures/invalid/duplicate-ids.yaml:1` | Duplicate rule IDs within one pack | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: duplicate IDs within one rule pack rejected. |
| `YAML-018` | yaml-loader-error | `rule-fixtures/invalid/backtracking-regex.yaml:1` | Nested-repeat regex rejected by safety lint | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: nested-repeat regex rejected by safe-regex lint. |
| `YAML-019` | yaml-loader-error | `rule-fixtures/invalid/malformed-project-config.yaml:1` | Malformed project configuration with unknown key | **config-error** | — | configuration-load | Activate fixture in .secret-scanner/rules/ or as project config; expected CLI exit 2. | CLI exit 2: unknown project config key rejected. |
| `YAML-017` | yaml-loader-error | `rule-fixtures/invalid/duplicate-pack-a.yaml + duplicate-pack-b.yaml:1` | Duplicate ID across two packs in one layer | **config-error** | — | configuration-load | Both packs are copied into the active project rule directory; expected CLI exit 2. | CLI exit 2: duplicate ID across project rule packs rejected. |
| `DEDUP-001` | deduplication | `credentials/duplicate-a.env:1` | Repeated value in first file | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-002` | deduplication | `credentials/duplicate-b.env:1` | Same value in a second file | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-003` | deduplication | `credentials/repeated-lines.env:1` | Same value on first line | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-004` | deduplication | `credentials/repeated-lines.env:2` | Same value on second line | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-005` | deduplication | `credentials/multi-match.env:1` | One value matching multiple rules | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | One finding; matched_rules contains api-key and project-overlap. |
| `DEDUP-006A` | deduplication | `credentials/different-values.env:1` | First of two distinct values | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-006B` | deduplication | `credentials/different-values.env:2` | Second of two distinct values | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected: 1 finding(s), api-key. |
| `DEDUP-007A` | deduplication | `credentials/multiple-on-line.env:1` | First credential on a line with two assignments | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected as one of two distinct findings on physical line 1. |
| `DEDUP-007B` | deduplication | `credentials/multiple-on-line.env:1` | Second credential on the same physical line | **detect** | `api-key` / CRITICAL | working-tree | Fingerprint includes path, line and value hash; same-line distinct values remain separate. | Detected as the second distinct finding on physical line 1. |
| `GIT-001` | git-history | `src/cpp/rotated.cpp:1` | Source credential introduction | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 1 finding(s), api-key. |
| `GIT-002` | git-history | `config/ini/rotating.ini:2` | Configuration credential introduction | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 2 finding(s), api-key. |
| `GIT-003` | git-history | `src/python/app.py:4` | Rotated source value in later commit | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 2 finding(s), api-key. |
| `GIT-004` | git-history | `config/ini/rotating.ini:2` | Modified configuration value in later commit | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 2 finding(s), api-key. |
| `GIT-005` | git-history | `credentials/repeated.env:1` | Same credential present in multiple changed blobs | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | One deduplicated finding retained at the earliest introducing commit. |
| `GIT-006` | git-history | `credentials/removed.env:1` | Credential removed from current tree | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 1 finding(s), api-key. |
| `GIT-007` | git-history | `credentials/deleted after release.env:1` | File deleted after containing a credential | **detect** | `password` / HIGH | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 1 finding(s), password. |
| `GIT-008` | git-history | `credentials/rename origin.env:1` | Credential file later renamed | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected under original path `credentials/rename origin.env` after rename. |
| `GIT-009` | git-history | `src/python/ephemeral.py:1` | Credential added and removed in separate commits | **detect** | `password` / HIGH | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 1 finding(s), password. |
| `GIT-010` | git-history | `infrastructure/kubernetes/merge-fixture.yaml:5` | Merge-side value retained in two-parent merge | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected on merge result; two-parent merge commit is recorded. |
| `GIT-011` | git-history | `infrastructure/kubernetes/merge-fixture.yaml:4` | Main-side value retained through merge | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 3 finding(s), api-key. |
| `GIT-012` | git-history | `credentials/branch-only.env:1` | Credential on unmerged local branch absent from main | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected from unmerged `audit/branch-only` ref. |
| `GIT-013` | git-history | `src/python/app.py:4` | Value in commit tagged v0.1-synthetic-exposure | **detect** | `api-key` / CRITICAL | git-history | History scans all reachable refs and retains introducing commit metadata. | Detected: 2 finding(s), api-key. |
| `GIT-014` | classification | `src/python/app.py:4` | Current source value also present in history | **detect** | `api-key` / CRITICAL | combined | Expected status is both; worktree location takes precedence while history metadata is retained. | Combined finding status is both. |
| `STG-001` | staged-index | `credentials/staged-probe.env:1` | Index-only staged API assignment while worktree stays placeholder | **detect** | `api-key` / CRITICAL | staged | Default working-tree mode scans Git index separately and labels this finding staged. | Detected from the index with source/status staged; placeholder worktree stayed clean. |
| `FP-013` | false-positive | `SCENARIO_MANIFEST.md:47` | A source-file path inside scenario prose | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-014` | false-positive | `SCENARIO_MANIFEST.md:65` | A private-key fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-015` | false-positive | `SCENARIO_MANIFEST.md:119` | A webhook fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-016` | false-positive | `SCENARIO_MANIFEST.md:127` | A custom webhook path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-017` | false-positive | `SCENARIO_MANIFEST.md:128` | An allowlist fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-018` | false-positive | `SCENARIO_MANIFEST.md:129` | An invalid YAML fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-019` | false-positive | `SCENARIO_MANIFEST.md:131` | A severity fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-020` | false-positive | `SCENARIO_MANIFEST.md:132` | A confidence fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-021` | false-positive | `SCENARIO_MANIFEST.md:134` | A duplicate-ID fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-022` | false-positive | `SCENARIO_MANIFEST.md:135` | A regex fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-023` | false-positive | `SCENARIO_MANIFEST.md:136` | A configuration fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
| `FP-024` | false-positive | `SCENARIO_MANIFEST.md:137` | A duplicate-pack fixture path inside documentation | **no-detect** | — | working-tree | The entropy detector should not classify documentation path text as a credential. | FALSE POSITIVE: 1 finding(s), High entropy string. |
## Git history map

- Clean initial project: `cbe37eaad829`.
- Historical source exposure and annotated tag `v0.1-synthetic-exposure`: `81c8851667ce`.
- Configuration introduction, rotation, removal, rename, and deletion occur in separate commits on `main`.
- Merge commit: `9fc23439ee73`; it has two parents and resolves edits to `infrastructure/kubernetes/merge-fixture.yaml`.
- Unmerged local branch `audit/branch-only`: `d4b8ec611406`; its credential file is absent from `main` and reachable through `git log --all`.
- `merge-credentials` is retained as a local ref. No remote is configured.

## Known implementation boundaries

- No built-in parser handles Python, Rust, C/C++, JavaScript/TypeScript, JSON, YAML, TOML, INI, XML, Terraform, Docker, Kubernetes or notebooks. Findings in these formats come from plain-text lines; there is no key-path extraction, JSON unescaping, Kubernetes base64 decoding or multiline joining.
- ZIP and tar archives are not unpacked.
- `.gitignore` is not applied. Built-in skip directories/extensions, NUL-byte binary detection, and the default 2,000,000-byte per-file limit apply.
- History uses reachable local refs, changed blobs, rename detection, and earliest occurrence deduplication; combined findings use path, line and secret hash, with working-tree source priority.
- Multiple rules matching one value are grouped into one finding with `matched_rules`; repeated values on different lines or paths remain separate.
- Entropy uses default threshold 3.9 and candidate length 20–100; signature matches do not depend on entropy.
- Only console and JSON reports are implemented; SARIF, HTML and CSV are unsupported.
