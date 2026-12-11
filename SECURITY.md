# Security policy

## Supported versions

OpenPlaceRules is published from the `main` branch of this repository, which serves
https://openplacerules.org and the MCP server image. Only `main` is supported;
please reproduce any issue against the latest commit on `main`.

## Reporting a vulnerability

Please report security issues privately by email to hello@openplacerules.org with
the subject "Security report". Include the affected file or endpoint, steps to
reproduce, and the impact you observed. Please do not open a public issue for a
vulnerability.

We aim to acknowledge reports within 7 days and will keep you updated while we
fix the issue. Please give us reasonable time to fix it before disclosing it
publicly.

## Scope

In scope: the website and static JSON API, the MCP server, the embeddable widget,
the agent skill in `skills/`, and the GitHub Actions workflows in this repository.

Out of scope: the content of third-party sources that registry entries cite.
If a cited rule is wrong or out of date, open an issue or use the correction form
instead; that is a data issue, not a security issue.

## Scanner notes

Notes for automated scanners and reviewers:

- The verification tests (`tests/verifier.test.js`, `tests/verify_claim.test.js`
  and `tests/fixtures/validator_corpus.js`) use obviously synthetic values such
  as `pr-testtoken0123456789` to exercise owner verification against local mock
  servers. They are test fixtures, not credentials, and grant access to nothing.
- `tests/widget.test.js` runs the built widget bundle inside Node's `vm` sandbox
  to check what it does, and checks that the bundle does not contain dynamic
  code execution. No untrusted input is executed anywhere in this repository.
