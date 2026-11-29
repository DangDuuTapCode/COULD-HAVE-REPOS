# Category Guidelines

This document defines the exact scope boundaries for every category in `categories/` and provides tie-breaker rules for multi-domain repositories.

---

## Domain Scope Boundaries

* **Artificial Intelligence (`artificial-intelligence.md`):** LLM orchestration, agent frameworks, local LLM runtimes, inference servers, and multimodal reasoning interfaces.
* **Harness (`harness.md`):** Agent harness architecture, recursive harness composition, and research focused on evaluating or improving the environments and control layers around autonomous agents.
* **Machine Learning (`machine-learning.md`):** Tensor and deep learning frameworks, classical ML algorithms, model serialization standards, and experiment tracking.
* **Robotics (`robotics.md`):** Robot middleware (ROS/ROS 2), kinematics, SLAM, autonomous navigation, flight controllers, and rigid-body physics simulators.
* **Software Engineering (`software-engineering.md`):** System design guides, architectural patterns, durable workflow engines, and software engineering career roadmaps.
* **Web Development (`web-development.md`):** Frontend UI libraries, backend HTTP/API frameworks, web bundlers, and CSS frameworks.
* **Mobile Development (`mobile-development.md`):** Native iOS/Android reference apps, cross-platform mobile SDKs, and mobile build platforms.
* **Cybersecurity (`cybersecurity.md`):** Vulnerability scanners, secret detection tools, penetration testing proxies, and secure coding cheat sheets.
* **Data Science (`data-science.md`):** DataFrame engines, embedded analytical (OLAP) databases, statistical libraries, and ETL workflow orchestrators.
* **DevOps & Cloud (`devops-cloud.md`):** Container orchestration, infrastructure as code, metrics collection, and observability dashboards.
* **Computer Science (`computer-science.md`):** Operating system kernels, compiler toolchains, relational databases, and fundamental algorithms.
* **Developer Tools (`developer-tools.md`):** Command-line utilities, terminal editors, Git TUIs, and language package managers.
* **Education & Learning (`education-learning.md`):** Self-taught CS curricula, open technical book indexes, coding study plans, and build-from-scratch tutorials.
* **Design & Creative (`design-creative.md`):** 3D graphics engines, digital whiteboards, 3D modeling suites, and collaborative UI design platforms.

---

## Multi-Domain Tie-Breaker Rules

When a repository could reasonably fit two categories, apply these rules in order:

1. **Core Artifact Rule:** Classify by what the repository *is*, not what it *integrates with*. (Example: `fastapi` is a web API framework -> `web-development.md`, even though it is often used to serve ML models.)
2. **Engine Over Application Rule:** Foundational execution engines belong in their technical domain rather than general developer tools. (Example: `duckdb` -> `data-science.md`; `llvm-project` -> `computer-science.md`.)
3. **Educational Intent Rule:** If a repository's primary purpose is teaching concepts rather than serving as a production dependency, place it in `education-learning.md` (for broad curricula/books) or the specific domain category if it is a domain-specific algorithm reference (e.g., `PythonRobotics` -> `robotics.md`).

---

## Adding New Categories

A new category file is normally created only when:
1. At least **five** verified repositories qualify for the domain.
2. Placing them in existing categories would cause significant ambiguity or clutter.
3. A clear scope boundary is added to this document and `categories/README.md`.

**Maintainer-approved exception:** A distinct emerging research area may receive a specialist category before reaching five entries when its technical scope cannot be represented accurately by an existing category. Such a category must remain narrowly scoped and should be reassessed as the directory grows. The Harness category currently follows this exception.
