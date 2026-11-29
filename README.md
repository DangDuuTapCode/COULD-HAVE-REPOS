# COULD HAVE REPOS

**A Curated Global Repository Directory**

A curated index of notable open-source repositories, developer tools, research projects, and learning resources. Each entry is organized by its primary technical domain and reviewed against documented quality and maintenance criteria.

## Mission

Software discovery on GitHub is noisy. Trending feeds favor short-term hype, and unmoderated link lists quickly decay into unmaintained bookmarks. **COULD HAVE REPOS** provides a structured, high-signal reference directory for developers, students, researchers, and engineers seeking well-engineered open-source software.

Every listed repository is evaluated for technical merit, documentation clarity, originality, and practical utility rather than star count alone.

## Categories

Repositories are assigned to **one primary technical domain** based on their core engineering purpose. Refer to the [Category Guidelines](./docs/category-guidelines.md) for boundary definitions and multi-domain placement rules.

| Category | Primary Technical Scope |
| -------- | ----------------------- |
| [Artificial Intelligence](./categories/artificial-intelligence.md) | LLM tooling, autonomous agents, inference runtimes, and multimodal systems |
| [Harness](./categories/harness.md) | Agent harness architecture, recursive orchestration, and evaluation environments |
| [Machine Learning](./categories/machine-learning.md) | Model training frameworks, classical ML libraries, MLOps, and model standards |
| [Robotics](./categories/robotics.md) | Kinematics, control systems, ROS packages, flight stacks, and physics simulation |
| [Software Engineering](./categories/software-engineering.md) | System architecture, design patterns, workflow orchestration, and reliability |
| [Web Development](./categories/web-development.md) | Frontend libraries, backend frameworks, APIs, build tools, and web standards |
| [Mobile Development](./categories/mobile-development.md) | Native iOS/Android tooling, cross-platform frameworks, and mobile SDKs |
| [Cybersecurity](./categories/cybersecurity.md) | Application security, vulnerability scanners, secret detection, and defense guides |
| [Data Science](./categories/data-science.md) | Data processing engines, analytical databases, statistical tools, and pipelines |
| [DevOps & Cloud](./categories/devops-cloud.md) | Containers, orchestration, infrastructure as code, and observability platforms |
| [Computer Science](./categories/computer-science.md) | Operating system kernels, compilers, relational databases, and core algorithms |
| [Developer Tools](./categories/developer-tools.md) | CLI utilities, editors, package managers, and terminal productivity software |
| [Education & Learning](./categories/education-learning.md) | Open curricula, interactive tutorials, technical books, and structured roadmaps |
| [Design & Creative](./categories/design-creative.md) | 3D graphics engines, diagramming tools, design platforms, and creative software |

## Featured Collections

Collections group repositories across technical domains by shared characteristics, maturity level, or deployment model. See the [Collections Overview](./collections/README.md) for selection criteria.

- **[Beginner Friendly](./collections/beginner-friendly.md):** Approachable codebases, clear documentation, and structured learning repositories.
- **[Most Influential](./collections/most-influential.md):** Foundational open-source projects that shaped modern software infrastructure.
- **[Research Projects](./collections/research-projects.md):** Reference implementations, scientific simulators, and experimental architectures.
- **[Production Ready](./collections/production-ready.md):** Mature, battle-tested software suitable for critical production workloads.
- **[Hidden Gems](./collections/hidden-gems.md):** High-craft, high-utility repositories that deserve broader recognition.
- **[Open Source Alternatives](./collections/open-source-alternatives.md):** Transparent, community-auditable replacements for proprietary software.
- **[Self-Hosted Projects](./collections/self-hosted.md):** Applications designed for independent deployment and data ownership.

## Curation Principles

1. **Quality Over Quantity:** Inclusion requires demonstrable code quality, clear documentation, and sustained utility.
2. **Verified Accuracy:** Descriptions are neutral, factual, and free of exaggerated marketing claims.
3. **Single Primary Home:** Each repository appears in exactly one category to prevent duplication and drift.
4. **Lifecycle Transparency:** Maintenance status (`Active`, `Mature`, `Archived`, `Experimental`) is tracked explicitly for every entry.

## Contributing

Contributions are welcome from developers and researchers worldwide. Before submitting a repository or editing an existing entry:

1. Review the [Quality Standards](./docs/quality-standards.md) and [Curation Policy](./docs/curation-policy.md).
2. Search `categories/` to confirm the repository is not already listed.
3. Follow [CONTRIBUTING.md](./CONTRIBUTING.md) to submit a pull request or open a structured issue.

## Documentation & Governance

- [Project Vision](./docs/vision.md): Long-term goals, audience, and editorial philosophy.
- [Curation Policy](./docs/curation-policy.md): Inclusion criteria, rejection reasons, and conflict-of-interest rules.
- [Quality Standards](./docs/quality-standards.md): Technical, documentation, and maintenance benchmarks.
- [Repository Submission Guide](./docs/repository-submission-guide.md): Step-by-step walkthrough for adding entries.
- [Category Guidelines](./docs/category-guidelines.md): Domain boundaries and tie-breaker rules.
- [Maintenance Policy](./docs/maintenance-policy.md): Link verification, archival handling, and review cadence.
- [Code of Conduct](./CODE_OF_CONDUCT.md): Community participation standards.
- [Security Policy](./SECURITY.md): Reporting malicious links, compromised repositories, or security concerns.

## Repository Quality Checks

The repository audit runs on pushes, pull requests, and a weekly schedule. It checks category table structure, duplicate primary entries, collection-to-category references, local Markdown links, and upstream GitHub metadata.

The audit distinguishes structural failures from metadata warnings. Language, license, and maintenance signals can require editorial review and are not treated as automatic proof of project quality. See [the audit script](scripts/audit_repositories.py) and [the workflow](.github/workflows/repository-audit.yml).

## License

This directory is licensed under the MIT License. See [LICENSE](./LICENSE) for full terms.
