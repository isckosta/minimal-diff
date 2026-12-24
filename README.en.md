# Minimal Diff

**A universal skill for AI agents to implement only what is necessary.**

![Agent Skills](https://img.shields.io/badge/Agent%20Skills-compatible-5865F2)
![Language agnostic](https://img.shields.io/badge/language-agnostic-64748b)
![Dependencies](https://img.shields.io/badge/runtime%20dependencies-0-22863a)
[![Tests](https://github.com/isckosta/minimal-diff/actions/workflows/tests.yml/badge.svg)](https://github.com/isckosta/minimal-diff/actions/workflows/tests.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-blue)

> Smaller diff. Lower complexity. Same requirement fulfilled.

```bash
npx skills add isckosta/minimal-diff
```

[Português](./README.md) · [Installation & management](#installation) · [Releases](https://github.com/isckosta/minimal-diff/releases)

Minimal Diff is a complexity-minimization policy — from specification to review — independent of language, framework, architecture, IDE, or AI agent. Its goal is not simply to write less code, but to produce the **smallest functionally correct, safe, sufficient diff that stays consistent with the existing codebase**.

## Project status

- **Current stable version:** v1.0.0.
- **Validated:** skill structure, eval catalog, and diff-measurement infrastructure, covered by automated tests.
- **Not yet validated:** effectiveness of the skill in real agent runs. The comparative pilot (with × without the skill) is prepared, but results have not been published yet — until then, no claims of effectiveness should be made.

## The problem

Much of the friction with AI-assisted development tools comes from confusing the *ability* to implement with the *need* to implement. Given a targeted request, agents often create abstractions, interfaces, services, helper methods, configurations, and tests that go far beyond the original scope.

Minimal Diff acts as a containment mechanism for that behavior. The skill guides specification, planning, implementation, and review for features, bug fixes, maintenance, and focused refactors, keeping changes strictly within what is demonstrably necessary.

**Additional complexity requires concrete technical justification.**

## Core principles

| Principle | Expected behavior |
| --- | --- |
| Minimal Diff | Change only what is strictly necessary. |
| Scope Discipline | Do not expand beyond the requested scope. |
| KISS | Prefer the simplest correct solution. |
| YAGNI | Do not implement hypothetical needs. |
| DRY | Do not introduce unnecessary duplication. |
| Reuse First | Look for existing solutions before creating new ones. |
| Convention First | Respect existing project patterns. |
| No Speculation | Do not invent requirements. |
| Behavior Preservation | Preserve behavior unrelated to the task. |
| Stop When Done | Stop implementing once requirements are satisfied. |

The skill requires justification to add complexity, not to avoid it.

## How it works

Before writing code, the agent should understand the existing behavior and identify the smallest possible change surface. The flow below represents implementation; in active workflows, the skill also applies to earlier stages without restarting them.

```mermaid
flowchart TD
    A["01 · Understand — Identify the requested behavior"] --> B["02 · Inspect — Investigate existing code and patterns"]
    B --> C["03 · Reuse — Look for reusable implementations"]
    C --> D["04 · Minimize — Identify the smallest correct change"]
    D --> E["05 · Implement — Modify exclusively what is needed"]
    E --> F["06 · Verify — Validate behavior, security, and regressions"]
    F --> G["07 · Audit Diff — Remove unnecessary changes"]
    G --> H["08 · Stop — Finish without opportunistic improvements"]
```

### Priority order

Functional correctness → Security and data integrity → Explicit requirements → Behavior preservation → Project conventions → Reuse → Diff minimization.

Never sacrifice correctness, security, or readability merely to reduce the number of modified lines.

## Minimal Diff Gate

What sets this skill apart is requiring the agent to review its own output from an elimination perspective. Telling an AI to write simple code is not enough: every block of the change must justify its existence.

```mermaid
flowchart TD
    A["Change block"] --> B{"Is it really necessary?"}
    B -->|No| C["Remove"]
    B -->|Yes| D{"Is there a simpler solution?"}
    D -->|Yes| E["Simplify"]
    D -->|No| F["Keep"]
    C -.-> G["Revalidate behavior and diff"]
    E -.-> G
    F --> G
    classDef remove fill:#fee2e2,stroke:#dc2626,color:#7f1d1d
    classDef simplify fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef keep fill:#dcfce7,stroke:#16a34a,color:#14532d
    class C remove
    class E simplify
    class F keep
```

For each block in the diff, the agent checks whether it serves a requirement, whether it can be removed, whether reusable code exists, whether a simpler alternative is available, and whether it introduces duplication, complexity, or regressions.

The idea is to invert the default agent mindset: instead of asking what else can be implemented, ask what can still be removed.

## Practical example: adding a filter in Laravel

**Request:** add a status filter to an orders listing.

Assume the project already has an `applySearchFilter` method capable of performing this kind of filtering.

### Overengineered implementation

```diff
+ OrderStatusFilter.php
+ OrderFilterInterface.php
+ OrderFilterService.php
+ OrderStatusEnum.php
  OrderController.php           (modified)
  OrderRepository.php           (modified)
  AppServiceProvider.php        (modified)
+ OrderStatusFilterTest.php
+ OrderFilterServiceTest.php
```

**+187 lines · 9 files touched · 6 new files**

### Minimal Diff implementation

Assuming the existing method properly satisfies the requirement:

```diff
  OrderRepository.php           (modified)
  OrderListTest.php             (modified)
```

**+5 lines · 2 files touched · 0 new files**

### Change surface comparison

```mermaid
xychart-beta
    title "Lines added (illustrative example)"
    x-axis ["Without Minimal Diff", "With Minimal Diff"]
    y-axis "Lines added" 0 --> 200
    bar [187, 5]
```

| Metric | Without Minimal Diff | With Minimal Diff | Reduction |
| --- | ---: | ---: | ---: |
| Lines added | 187 | 5 | 97.3% |
| Files touched | 9 | 2 | 7 files (77.8%) |
| New files | 6 | 0 | 100% |

> These numbers are hypothetical, used only to illustrate the difference in change surface. They are not benchmark results or an executed implementation. The size of a real diff depends on the requirement and the project.

Filter classes, interfaces, or services are not inherently bad — in this scenario, they simply lack technical justification.

## Structure and installation

The skill follows the open [Agent Skills](https://agentskills.io/specification) format, with YAML frontmatter and Markdown instructions.

```text
minimal-diff/
├── LICENSE
├── README.md
├── README.en.md
├── skills/
│   └── minimal-diff/
│       ├── LICENSE
│       ├── SKILL.md
│       └── references/
│           └── integrations/
│               ├── kiro.md
│               ├── spec-kit.md
│               └── superpowers.md
├── tests/
├── evals/
└── .github/workflows/
```

No scripts, external runtime dependencies, templates, custom subagents, or mandatory tool configurations. The core is the single source of truth; the three Markdown references contain only workflow-specific guidance.

### Installation

Use the [Skills CLI](https://github.com/vercel-labs/skills) (Node.js 22.20 or later). It manages each agent's directory layout; no custom installer is needed.

```bash
# Current project
npx skills add isckosta/minimal-diff

# Global, for all projects (interactive agent selection)
npx skills add isckosta/minimal-diff -g

# Specific agent, non-interactive
npx skills add isckosta/minimal-diff --skill minimal-diff -a codex -y

# Pinned stable version (does not track main)
npx skills add isckosta/minimal-diff@v1.0.0 --skill minimal-diff
```

To install for another agent, see the [official agent identifier list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). To update or remove a project-level installation:

```bash
npx skills update minimal-diff -p
npx skills remove minimal-diff
```

Use `-g` to manage global installations. Tag-pinned installations must be updated explicitly to another version. The `skills/minimal-diff/` directory contains only the core, integration adapters, and license; tests and evals are not part of the installed package.

#### Manual installation (without Node.js)

1. Clone or download this repository.
2. Copy the entire `skills/minimal-diff/` directory into your agent's skills location. Check your environment's documentation for the appropriate project or global directory.
3. Start or reload your agent session if needed, and invoke the skill by name or through your environment's discovery mechanism.

In environments that do not support Agent Skills, provide the contents of [`SKILL.md`](./skills/minimal-diff/SKILL.md) directly as agent instructions or task context. Also include the matching integration reference when a workflow is active and the agent cannot read relative files. There is no single install command or path that applies to all agents.

### Usage

```text
Use the minimal-diff skill to add a status filter to the orders listing.
Reuse existing implementations and review the final diff before finishing.
```

It can also be applied after an implementation has already been written:

```text
Apply the Minimal Diff Gate to the changes in this task.
Remove unnecessary code, avoidable duplication, and unjustified abstractions,
preserving the requested behavior and tests.
Do not alter pre-existing user changes.
```

## Agent and methodology compatibility

The skill is structured without tool-specific dependencies, allowing use in agents that support Agent Skills or can load Markdown instructions.

| Tool | Usage |
| --- | --- |
| Cursor | Agent Skill, in environments supporting the format. |
| Claude Code | Agent Skill, in environments supporting the format. |
| OpenAI Codex | Agent Skill, in environments supporting the format. |
| GitHub Copilot | Agent Skill, in environments supporting the format. |
| Gemini CLI | Agent Skill, in environments supporting the format. |
| OpenCode | Agent Skill, in environments supporting the format. |
| Kiro | [Integration with Specs and Steering](skills/minimal-diff/references/integrations/kiro.md). |
| GitHub Spec Kit | [Integration with requirements, planning, and execution](skills/minimal-diff/references/integrations/spec-kit.md). |
| Superpowers | [Integration with skills, TDD, and subagents](skills/minimal-diff/references/integrations/superpowers.md). |
| Other agents | Instructions provided directly in context. |

This table describes intended integration forms, not a tested compatibility matrix. Portability of instructions does not guarantee that every agent discovers the file automatically or follows every rule strictly — that is an inherent limitation of probabilistic AI models.

### Integration with specification tools

Minimal Diff is not a competing methodology to Kiro, GitHub Spec Kit, or Superpowers. It is a **cross-cutting complexity-minimization policy**, applicable regardless of the chosen methodology.

```mermaid
flowchart TD
    subgraph P["Planning and specification"]
        direction LR
        K["Kiro"]
        S["GitHub Spec Kit"]
        U["Superpowers"]
    end
    K --> A["Implementation agent — Cursor, Claude Code, Codex, or other"]
    S --> A
    U --> A
    A --> M["Minimal Diff — Complexity containment policy"]
    M --> R["Scope · Reuse · Validation · Audit"]
    R --> D["Minimal, functionally correct diff — Ready for technical review"]
```

Planning defines **what** should be implemented. The agent executes the task. Minimal Diff evaluates **how much really needs to be done**, from specification through review, without removing approved requirements.

### Workflow-Aware Architecture

The core identifies the active workflow and stage, loading the relevant reference on demand (*Progressive Disclosure*). In standalone mode, no integration is needed. Directories or installed skills alone are not proof of activation.

```mermaid
flowchart TD
    C["SKILL.md — universal core"] --> W{"Active workflow?"}
    W -->|None| N["Standalone — core only"]
    W -->|Kiro| K["kiro.md"]
    W -->|Spec Kit| S["spec-kit.md"]
    W -->|Superpowers| U["superpowers.md"]
    W -->|Other| O["Core + equivalent artifacts"]
    N --> G["Current-stage gates"]
    K --> G
    S --> G
    U --> G
    O --> G
    G --> D["Minimal Diff Gate before delivery"]
```

| Gate | Purpose |
| --- | --- |
| Scope Gate | Trace requirements to original intent and avoid speculative scope. |
| Complexity Gate | Avoid architecture and tasks without demonstrable need. |
| Implementation Gate | Implement only what is needed, reusing existing code. |
| Minimal Diff Gate | Audit the necessity of each change and revalidate the result. |

Gates fit into existing stages; they are not a parallel workflow and do not require additional documents.

| Integration | Specialized context |
| --- | --- |
| [Kiro](skills/minimal-diff/references/integrations/kiro.md) | Feature Specs, Bugfix Specs, design, tasks, and steering. |
| [GitHub Spec Kit](skills/minimal-diff/references/integrations/spec-kit.md) | Constitution, spec, plan, tasks, analyze, and implement. |
| [Superpowers](skills/minimal-diff/references/integrations/superpowers.md) | Brainstorming, plans, TDD, delegated execution, and review. |

## Anti-patterns addressed

| Anti-pattern | Prevention mechanism |
| --- | --- |
| Overengineering | Complexity budget |
| Gold plating | Scope discipline |
| Premature abstraction | Mandatory justification |
| Copy-paste programming | Reuse First |
| Shotgun surgery | Localized changes |
| Dead code | Diff audit |
| Speculative generality | Ban on hypothetical requirements |
| Feature creep | Explicit acceptance criteria |
| Regression | Behavior preservation |
| Test bloat | Risk-proportional tests |
| Reinventing the wheel | Prior codebase inspection |
| Opportunistic refactoring | Scope restriction |
| Accidental complexity | Minimal Diff Gate |

## Skill definition

The file [`skills/minimal-diff/SKILL.md`](./skills/minimal-diff/SKILL.md) (currently written in Portuguese) is the single source of truth for the skill definition. It covers mission, priorities, inspection, workflow discovery, stage gates, delegated execution, scope and traceability, reuse, implementation constraints, duplication, complexity budget, execution, validation, diff audit, and completion criteria.

## Tests and evaluations

Structural tests and reference fixtures run in GitHub Actions with no AI model calls. Run locally from the repository root with Python 3.11+:

```bash
python -m unittest discover -s tests -v
python -B evals/verify.py 0 evals/fixtures
```

For behavioral and integration evals, see [evals/evals.json](evals/evals.json), [evals/PROTOCOL.md](evals/PROTOCOL.md), and the detailed Portuguese guide in [README.md](./README.md#testes-e-avaliações).

- Case 4 (Laravel) requires `EVAL_VENDOR` pointing to isolated Illuminate dependencies and PHP 8.3.
- Case 5 (TypeScript) runs when `EVAL_TYPESCRIPT=1` (works with Node.js 22.18+ or 24 native type stripping).

### Versioning and releases

Stable versions follow [SemVer](https://semver.org/). From a commit on `main` with subject `chore(release): vX.Y.Z` and release notes in the body, CI runs validations and, only on success, creates the annotated Git tag and publishes the corresponding GitHub Release. Published tags are never rewritten.

## Limitations and guarantees

Minimal Diff is not a linter, static analyzer, or deterministic enforcement mechanism. It guides the agent, but cannot mathematically guarantee the smallest possible diff, zero bugs, or full adherence to instructions.

For stronger guarantees — especially in enterprise environments — pair the skill with deterministic CI checks, static analysis, duplication detection, and code review. Do not use a fixed line-count limit as an approval gate: a small diff can still be architecturally wrong.

## Philosophy

**Every line of code added represents a future maintenance cost.**

**Every abstraction must justify its existence.**

**Every change must justify its presence in the diff.**

The best implementation is not the one that demonstrates the most technical ability. It is the one that solves the problem completely with the least necessary complexity.
