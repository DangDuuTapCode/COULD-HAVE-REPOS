# Contributing to COULD HAVE REPOS

Thank you for helping build a reliable, globally useful directory of open-source repositories. Every contribution is reviewed for accuracy, clarity, and adherence to our editorial standards.

---

## Ways to Contribute

* **Suggest a Repository:** Open a [Repository Suggestion](.github/ISSUE_TEMPLATE/suggest-repository.yml) issue or submit a pull request directly to the appropriate category file.
* **Improve Existing Entries:** Fix outdated descriptions, update project status (`Active`, `Mature`, `Archived`, `Experimental`), or clarify technical scope.
* **Report Broken Links:** Flag dead URLs, moved repositories, or archived projects using the [Report Issue](.github/ISSUE_TEMPLATE/report-issue.yml) template.
* **Propose a New Category:** Suggest a new top-level technical domain only when at least five qualifying repositories cannot fit cleanly into existing categories.

---

## Repository Quality Requirements

Before proposing a repository, verify that it meets the thresholds defined in [Quality Standards](docs/quality-standards.md):

1. **Public & Accessible:** Hosted in a public GitHub repository with a clear open-source license (OSI-approved or equivalent permissive/copyleft license).
2. **Real Engineering or Educational Value:** Must be a substantive tool, library, framework, research codebase, or structured educational resource—not a thin wrapper, empty placeholder, or promotional landing page.
3. **Clear Documentation:** Includes a coherent `README.md` explaining what the project does, how to install or use it, and its technical scope.
4. **Verified Existence:** You have personally visited the repository URL and verified its primary language, purpose, and maintenance status.
5. **No Self-Promotion Without Disclosure:** Maintainers may submit their own projects only if they disclose affiliation in the pull request and the repository independently meets all quality standards.

---

## Entry Formatting Standard

Every entry in `categories/*.md` must follow the exact Markdown table schema used in that file:

```markdown
| [owner/repo](https://github.com/owner/repo) | Concise, neutral explanation of what the project does. | Language | Project Type | Concrete engineering or educational reason to explore it. | Status |
```

### Writing Rules
* **Repository Link:** Use `[owner/repo](https://github.com/owner/repo)` pointing to the canonical repository root (no trailing slashes, branch fragments, or tracking parameters).
* **Description:** One clear, factual sentence (10–22 words). Avoid superlatives such as "best," "revolutionary," "blazingly fast," or "game-changing."
* **Primary Language:** Match the dominant language reported by GitHub (e.g., `Python`, `Rust`, `TypeScript`, `C++`, `Go`, `Markdown`).
* **Project Type:** Use standard terms such as `Library`, `Framework`, `Application`, `CLI Tool`, `Inference Engine`, `Database`, `Curriculum`, or `Reference Guide`.
* **Why It Matters:** State the specific technical advantage, architectural clarity, or problem solved.
* **Project Status:** Must be one of `Active`, `Mature`, `Archived`, or `Experimental`.

---

## Category & Duplicate Rules

1. **One Primary Category:** Each repository belongs to **one** file in `categories/`. Consult [Category Guidelines](docs/category-guidelines.md) if a project spans two domains.
2. **Alphabetical Ordering:** Insert new rows in alphabetical order by `owner/repo` within the target table.
3. **Duplicate Prevention:** Search across all files in `categories/` before adding an entry. If a repository already exists in another category, do not add a second copy; instead, propose it for an appropriate page in `collections/` if warranted.

---

## Pull Request Process

1. Fork `DangDuuTapCode/COULD-HAVE-REPOS` and create a descriptive branch (e.g., `add/duckdb-data-science`).
2. Add or update the entry following the formatting rules above.
3. Complete the checklist in [PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md).
4. Submit your pull request. Maintainers review submissions for link validity, factual accuracy, category fit, and neutral phrasing.
