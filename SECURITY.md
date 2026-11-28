# Security Policy

## Scope

**COULD HAVE REPOS** is a documentation and metadata directory containing links to third-party open-source repositories. While this repository does not distribute compiled binaries, security issues can still affect users through:

* **Malicious or Compromised Links:** A listed GitHub repository whose ownership was transferred to a malicious actor or that distributes malware.
* **Typosquatting or Impersonation:** Entries pointing to fraudulent forks rather than canonical upstream repositories.
* **Workflow or Automation Vulnerabilities:** Security flaws in `.github/` workflows or repository configuration files.

---

## Reporting a Security Concern

If you discover a listed repository that has been compromised, hijacked, or linked to malicious payloads, or if you identify a vulnerability in this repository's configuration:

1. **Do not** promote or link to the malicious payload in public discussion threads.
2. Open an issue using the [Report Issue](.github/ISSUE_TEMPLATE/report-issue.yml) template marked as a security or broken-link concern, or contact the repository maintainer (`@DangDuuTapCode`) directly via GitHub.
3. Provide the exact file path in `COULD-HAVE-REPOS`, the affected URL, and factual evidence (such as an official security advisory or maintainer notice).

---

## Response Process

* Reports involving compromised external repositories are prioritized and delisted immediately upon verification.
* Canonical upstream URLs are restored only after official maintainer recovery is confirmed.
