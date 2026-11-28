# Repository Submission Guide

This guide walks through adding a new repository to **COULD HAVE REPOS**.

---

## Step 1: Verify Eligibility

Before opening a pull request or issue, check the target repository against [Quality Standards](quality-standards.md):
* Confirm the URL points to the canonical upstream repository (`https://github.com/owner/repo`).
* Check the commit history and latest releases to determine the accurate `Project Status` (`Active`, `Mature`, `Experimental`, or `Archived`).
* Search `categories/` to make sure the repository is not already listed.

---

## Step 2: Select the Primary Category

Review [Category Guidelines](category-guidelines.md) and choose the **single** category that best matches the repository's core engineering purpose.

If the repository also fits a cross-cutting collection (for example, `Beginner Friendly` or `Self-Hosted Projects`), you may add a corresponding entry in `collections/` in the same pull request.

---

## Step 3: Draft the Entry

Prepare a single table row matching the six-column schema:

```markdown
| [owner/repo](https://github.com/owner/repo) | Concise factual description of the repository. | Primary Language | Project Type | Specific technical reason why the project is worth exploring. | Project Status |
```

### Example Entry

```markdown
| [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | Line-oriented recursive search tool that respects gitignore rules by default. | Rust | CLI Search Tool | Combines finite automata regex engines with memory-mapped I/O for unmatched code search speed. | Mature |
```

---

## Step 4: Submit via Pull Request or Issue

* **Pull Request (Preferred):** Fork the repository, insert the row in alphabetical order inside the target `categories/*.md` file, and complete the checklist in `.github/PULL_REQUEST_TEMPLATE.md`.
* **Issue Submission:** If you prefer not to edit Markdown directly, open a [Repository Suggestion](../.github/ISSUE_TEMPLATE/suggest-repository.yml) issue with all required fields filled out.
