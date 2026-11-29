# Maintenance Policy

Long-term reliability requires periodic auditing so the directory does not decay into dead links and outdated status labels.

---

## Lifecycle Status Rules

Every repository entry carries one of four statuses:

* **`Active`:** Commits, releases, or issue responses occurred within the past 12 months.
* **`Mature`:** Stable, feature-complete software maintained with periodic security or compatibility updates.
* **`Experimental`:** Early-stage or research software whose APIs or architecture may change substantially.
* **`Archived`:** Marked read-only on GitHub or unmaintained upstream.

### Handling Archived Repositories
* When an upstream repository is archived on GitHub, its `Project Status` is updated to `Archived`.
* Archived entries are **retained** if they remain historically influential or educationally valuable (with a note in `Why It Matters` if relevant), and **removed** if they are broken utilities superseded by active tools.

---

## Periodic Audit Cadence

* **Automated Weekly Audit:** GitHub Actions checks category table structure, duplicate primary entries, collection-to-category references, local Markdown links, and upstream repository metadata. It runs weekly and on pushes and pull requests.
* **Quarterly Editorial Review:** A maintainer reviews language labels, license evidence, project descriptions, lifecycle classifications, ownership transfers, and whether each entry still meets the curation criteria.
* **Collection Sync:** Every repository referenced in `collections/` must have exactly one primary entry in `categories/`, and the collection must link to that correct category.

---

## Automated Audit Scope

The implementation lives in `scripts/audit_repositories.py` and `.github/workflows/repository-audit.yml`.

* Structural errors fail the workflow, including malformed category rows, duplicate primary entries, broken local links, and collection references that do not match the primary category.
* Metadata differences are reported as warnings for human review. GitHub's detected language, license field, archive flag, and last-push timestamp are useful signals, but they do not replace inspection of the upstream project.
* The audit does not execute third-party code, assess software security, or guarantee that a project is production-ready.
