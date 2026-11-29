# Categories Directory

Categories organize repositories by their **primary technical domain**—what the software is built to do at an architectural level.

---

## Taxonomy Rules

1. **Single Primary Category:** Every repository in **COULD HAVE REPOS** must appear in **exactly one** category file. This prevents duplicate entries, conflicting descriptions, and fragmented maintenance.
2. **Multi-Domain Tie-Breaker Rule:** Many modern tools span multiple domains (for example, an ML inference server touches both Machine Learning and DevOps). Place the repository according to its **primary engineering artifact**:
   * If its core contribution is model architecture, training, or inference algorithms, place it in [Machine Learning](machine-learning.md) or [Artificial Intelligence](artificial-intelligence.md).
   * If its core contribution is container orchestration, deployment, or cluster telemetry, place it in [DevOps & Cloud](devops-cloud.md).
   * If its core contribution is a general-purpose command-line workflow utility, place it in [Developer Tools](developer-tools.md).
3. **Cross-Cutting Discovery:** Repositories that are relevant across multiple contexts (such as beginner-friendly tools or self-hosted applications) can be cross-referenced in [Collections](../collections/README.md).

---

## Available Categories

| Category | File | Focus Areas |
| :--- | :--- | :--- |
| Artificial Intelligence | [artificial-intelligence.md](artificial-intelligence.md) | LLM runtimes, agent orchestration, reasoning frameworks, multimodal interfaces |
| Harness | [harness.md](harness.md) | Agent harness architecture, recursive orchestration, and evaluation environments |
| Machine Learning | [machine-learning.md](machine-learning.md) | Deep learning frameworks, classical ML, experiment tracking, model interoperability |
| Robotics | [robotics.md](robotics.md) | ROS 2 middleware, kinematics, autonomous navigation, physics simulation |
| Software Engineering | [software-engineering.md](software-engineering.md) | System design, architectural patterns, durable execution, engineering roadmaps |
| Web Development | [web-development.md](web-development.md) | Frontend UI libraries, backend web frameworks, API tooling, CSS systems |
| Mobile Development | [mobile-development.md](mobile-development.md) | Cross-platform mobile frameworks, native Android/iOS reference architectures |
| Cybersecurity | [cybersecurity.md](cybersecurity.md) | Vulnerability scanning, secret detection, application security, defense guides |
| Data Science | [data-science.md](data-science.md) | DataFrames, embedded analytical databases, statistical computing, ETL orchestration |
| DevOps & Cloud | [devops-cloud.md](devops-cloud.md) | Container orchestration, infrastructure as code, metrics, observability dashboards |
| Computer Science | [computer-science.md](computer-science.md) | Operating system kernels, compiler toolchains, relational databases, algorithms |
| Developer Tools | [developer-tools.md](developer-tools.md) | Terminal editors, CLI search/inspection tools, Git interfaces, package managers |
| Education & Learning | [education-learning.md](education-learning.md) | Computer science curricula, open technical books, build-from-scratch tutorials |
| Design & Creative | [design-creative.md](design-creative.md) | WebGL/3D engines, digital whiteboards, 3D modeling suites, collaborative UI design |

---

## Status Definitions

* **Active:** Receiving regular commits, issue triage, and releases.
* **Mature:** Feature-complete and stable; updates focus on maintenance, compatibility, and security.
* **Experimental:** Research-grade or early-stage architecture; APIs may change rapidly.
* **Archived:** Read-only or no longer maintained upstream; retained only for historical or educational significance.
