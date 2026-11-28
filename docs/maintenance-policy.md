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

* **Quarterly Link & Status Check:** Verify that all external GitHub URLs return `HTTP 200`, have not been transferred to unrelated owners, and reflect accurate maintenance status.
* **Duplicate & Formatting Check:** Confirm alphabetical ordering, consistent 6-column Markdown table syntax, and zero duplicate repository URLs across `categories/`.
* **Collection Sync:** Ensure every repository referenced in `collections/` still exists in its corresponding `categories/` file.

---

## Future Automation Readiness

The directory structure is intentionally designed to support lightweight GitHub Actions automation later without structural changes:
* Standardized `[owner/repo](https://github.com/owner/repo)` links allow automated URL and GitHub API status verification.
* Uniform 6-column Markdown tables allow automated linting for duplicate entries, alphabetical sorting, and valid status enums.
