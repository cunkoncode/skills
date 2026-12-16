# CI

- Platform: GitLab CI, `.gitlab-ci.yml` at the repo root.
- Required on every merge request:
  - the full test suite, with the command in `test.md`;
  - a dependency audit: `pip-audit -r requirements.txt`, failing the pipeline on any finding;
  - a secret scan with gitleaks.
- Every image is pinned to a version tag, never `latest`.
- No job prints a secret variable.
