# AI-SDLC

**From AI-assisted coding to a governed software development lifecycle.**

AI-SDLC is a question-driven, provider-neutral engineering playbook for AI coding agents. It helps individuals and teams move beyond prompt-to-code development by sharing a consistent process for requirements, design, planning, implementation, review, QA and release readiness.

Instead of standardizing which AI model everyone uses, AI-SDLC standardizes **how the team works**. Developers can use different compatible agents, retrieve the same engineering practices through Model Context Protocol (MCP), and continue work from the same project artifacts.

## What AI-SDLC provides

| Component | Purpose |
| --- | --- |
| Skills | Reusable, step-by-step engineering instructions |
| Agents | Specialist role definitions and responsibilities, such as requirements, design, development and QA |
| Loops | Ordered workflow steps, transitions, approval gates and bounded rework |
| Standards | Shared engineering policies and quality expectations |
| Templates | Consistent requirements, design, plans, reviews and other artifacts |
| Validators | Deterministic local checks for required artifacts, approvals and evidence |
| State | Persistent workflow progress, decisions and handoffs inside the project |

Skills and role definitions are instructions, not autonomous processes running on the server. Clients may use independent subagents where supported, or perform the roles sequentially and disclose that distinction.

## Architecture

```mermaid
flowchart TD
    subgraph CLIENTS["Choose your AI agent"]
        direction LR
        C1["Codex"]
        C2["Claude Code"]
        C3["Other MCP-compatible agents"]
    end
    C1 <--> MCP
    C2 <--> MCP
    C3 <--> MCP

    subgraph SERVER["Shared MCP server · FastMCP / Google Cloud Run"]
        MCP["MCP · Streamable HTTP"]
        MCP --- S["Skills<br/>What to do"]
        MCP --- A["Agents / Roles<br/>Who does it"]
        MCP --- L["Loops<br/>In what order"]
        MCP --- V["Validator source<br/>How to verify it"]
        MCP --- ST["Standards<br/>Which rules to follow"]
        MCP --- T["Templates<br/>How to document it"]
    end

    MCP -->|Client retrieves the playbook| O

    subgraph LOCAL["Client-side execution"]
        O["SDLC Orchestrator<br/>Coordinates skills, roles, loops and gates"]
        H["Human product owner / reviewer"] <-->|Decisions and approvals| O
        O --> R["Requirements"]
        R -->|Validate + approve| D["Design"]
        D -->|Validate + approve| P["Planning"]
        P -->|Plan + implementation approval| DEV["Development"]
        DEV -->|Tests + reviews| QA["QA"]
        QA -->|Current acceptance evidence| REL["Release readiness"]
        QA -.->|Approved defect repair| DEV
        REL -->|Readiness evidence| REPO["Project repository<br/>Docs · Code · State · Approvals · Tests"]
        O -.->|Persist context throughout| REPO
        O <-->|Separate authenticated access| GH["GitHub<br/>Issues · Branches · PRs"]
    end

    classDef client fill:#e2e8f0,stroke:#64748b,color:#1e293b
    classDef mcp fill:#334155,stroke:#64748b,color:#ffffff
    classDef skill fill:#dbeafe,stroke:#60a5fa,color:#1e40af
    classDef role fill:#ede9fe,stroke:#a78bfa,color:#6d28d9
    classDef loop fill:#ffedd5,stroke:#fb923c,color:#9a3412
    classDef validator fill:#dcfce7,stroke:#4ade80,color:#166534
    classDef standard fill:#fce7f3,stroke:#f472b6,color:#9d174d
    classDef template fill:#cffafe,stroke:#22d3ee,color:#155e75
    classDef phase fill:#f1f5f9,stroke:#94a3b8,color:#1e293b
    classDef human fill:#fef3c7,stroke:#f59e0b,color:#92400e
    class C1,C2,C3 client
    class MCP,O mcp
    class S skill
    class A role
    class L loop
    class V validator
    class ST standard
    class T template
    class R,D,P,DEV,QA,REL,REPO,GH phase
    class H human
```

**MCP delivers the shared playbook; the orchestrator coordinates it; the client agent executes it.** Validators run locally, and project artifacts preserve context across sessions.

The shared service is a stateless, read-only MCP catalog built with Python and FastMCP and hosted on Google Cloud Run. The coding agent retrieves the playbook, executes the workflow in its own workspace, and uses its own authenticated GitHub tooling. The server does not receive access to participant repositories, local files or GitHub credentials.

## Quick start — use the hosted MCP

**MCP endpoint (Streamable HTTP):**

```text
https://shared-ai-sdlc-90635965351.europe-west1.run.app/mcp
```

You do not need to clone this toolkit or deploy an MCP server to participate.

### 1. Prepare your environment

- Install and authenticate your preferred MCP-capable coding agent.
- Open a new project folder or an existing project repository (not the AI-SDLC toolkit repository).
- Have Git and Python 3.11+ available for the local workflow validator.
- If you want the agent to create issues or PRs, configure GitHub access separately using authenticated GitHub CLI (`gh`) or a compatible GitHub MCP integration. The AI-SDLC endpoint does not provide GitHub access.

### 2. Connect your coding agent

#### OpenAI Codex

Run in your terminal:

```bash
codex mcp add shared-sdlc --url https://shared-ai-sdlc-90635965351.europe-west1.run.app/mcp
codex mcp list
```

Start Codex from your project directory. If the server requires authentication, follow the configured authentication flow; use `codex mcp login shared-sdlc` if OAuth is supported.

[Codex MCP documentation](https://developers.openai.com/codex/mcp/)

#### Claude Code

Run from your project directory:

```bash
claude mcp add --transport http shared-sdlc https://shared-ai-sdlc-90635965351.europe-west1.run.app/mcp
claude mcp list
```

Start Claude Code and use `/mcp` to inspect the connection and authenticate if required.

[Claude Code MCP documentation](https://code.claude.com/docs/en/mcp)

#### Other MCP-compatible clients

Add a remote MCP server in your client's settings using:

- **Name:** `shared-sdlc`
- **Transport:** Streamable HTTP
- **URL:** the hosted endpoint above

Use your client's supported configuration and authentication flow. No custom plugin is required. Compatibility depends on the client and version; Codex and Claude Code are the primary workshop targets.

### 3. Verify the connection

Send your agent this short prompt:

> Use the shared-sdlc MCP server. Call list_skills, get_catalog_version and get_skill with the name sdlc-orchestrator. Confirm that you retrieved the actual results. Do not start implementation yet.

If the tools are missing, check that the MCP connection is enabled in your current session, restart the client if needed and verify authentication. Do not treat a normal browser visit to the MCP URL as a protocol-level connection test.

### 4. Start your project

Copy the following prompt into your connected coding agent. Replace the business brief with your own idea and let the workflow guide you through the remaining decisions.

```text
Use the shared AI-SDLC MCP server (shared-sdlc) as the source of truth
for how we develop this project.

Retrieve the sdlc-orchestrator skill, the workflow contract, the
catalog version, and the relevant skills, roles, loops, standards and
templates as you progress. Follow the actual workflow returned by MCP.

I am the product owner. You are my engineering team.

Project name: [PROJECT NAME]

Business idea:
[Describe the problem, intended users and what the product should do.
You do not need to specify every requirement or technical decision.]

Start from the current project workspace. Inspect it first. If it is
empty, initialize the project workflow; if it already contains SDLC
state, resume it rather than overwriting it.

Start with requirements, not code. Ask me grouped clarification
questions about the business scope, users, constraints, edge cases and
acceptance criteria. Recommend options where appropriate, but do not
invent answers or make unapproved scope decisions.

Guide me through requirements, design, planning, implementation,
testing, review, QA and release readiness using the shared playbook.

Persist decisions, approvals, requirements, design, the implementation
plan and workflow state in the project. Verify the repository and
GitHub access before creating issues or branches. Retrieve and review
the local validator with me before installing it; run the required
checks and report real results.

Pause at required approval gates and blockers. Do not skip steps,
invent approvals or test results, or proceed after failed validation.
Implement approved tickets in dependency order, review and test each
ticket, and prepare traceable pull requests.

Do not merge pull requests, publish releases or deploy without
explicit authorization. Report the current phase and next required
action whenever you pause.

Begin by retrieving the orchestrator and asking the first group of
requirements questions. Do not write application code yet.
```

You do not need a complete specification before starting. Clarifying the idea is part of the requirements loop.

## Example project — Purrfect Pantry

A small cat-themed shop demonstrates the workflow on a realistic product rather than an artificial coding task. It is an example, not a required tech stack or a specification of this toolkit.

Use the same kickoff prompt above with this brief:

```text
Project name: Purrfect Pantry

Business idea:
Ina is the founder and product owner of a small cat-themed shop.
Customers should be able to browse cat treats and other products,
add items to a cart and place an order without creating an account.

Ina and her staff need a way to sign in and manage the shop.
Ina should be able to manage products and inventory. Staff
permissions, order handling and inventory rules need clarification.

Stock must be tracked accurately so customers cannot order more
products than are available. We need to decide when stock is
reserved, how cancellations restore stock, how pickup and payment
work, and what is in scope for the first version.

I want to build this as a separate project. Ask me about the
repository, technology choices, target users and release scope.
Help me define the MVP before writing any code.
```

In this example, the workflow turns a short business idea into approved requirements, a technical design, a dependency-ordered backlog, and tested implementation increments. The product owner answers questions and approves decisions; the engineering agent maintains the artifacts. Different developers can pick up the next approved ticket without starting from scratch.

## The lifecycle

| Phase | Main activities | Outcome / gate |
| --- | --- | --- |
| 1. Requirements | Clarify scope, business rules and measurable acceptance criteria; review and validate | Approved requirements |
| 2. Design | Translate requirements into architecture, data models, interfaces and design decisions | Approved design |
| 3. Planning | Break work into traceable, dependency-ordered tickets and plan implementation | Approved plan before issue creation |
| 4. Development | Implement one approved ticket at a time; test, review code and security, prepare PR | Passing evidence and required authorization |
| 5. QA | Verify acceptance criteria, report defects, coordinate approved fixes and retest | Current QA evidence |
| 6. Release | Check integrated changes, tests, configuration, security, rollback and release notes | Release-readiness assessment |

Development includes code and security review per ticket, not just at the end of the project. QA reports defects rather than silently fixing implementation; approved repairs return to development and then QA retesting. Scope changes invalidate affected approvals and return the workflow to the appropriate earlier phase.

### Governance and quality gates

- Requirements, design, planning and implementation require explicit human approval at their respective gates.
- Approval records include artifact hashes; material changes invalidate affected approvals.
- Traceability connects requirements and acceptance criteria to tickets, tests, QA evidence and PRs.
- Missing or failed mandatory checks block advancement. Rework is bounded.
- Test evidence must refer to the current source candidate. Same-context reviews must not be described as independent reviews.
- External writes require explicit authorization; do not merge, publish a release or deploy automatically.
- Dependent tickets require verified integration of prerequisite work or an explicitly approved dependency branch.

AI-SDLC is an instruction-based reference governance workflow, not an unbypassable enforcement engine or compliance product. Validators check structure and evidence; they cannot prove that recorded claims are true or that software is defect-free. Use CI, branch protection and independent reviewers to strengthen enforcement.

## Continue across sessions and agents

The project—not the conversation—is the durable source of truth. The agent maintains artifacts such as:

```text
your-project/
├── .sdlc/
│   ├── state.json
│   └── tools/
│       └── check.py
└── docs/
    ├── business-requirements.md
    ├── requirements.md
    ├── design.md
    ├── implementation-plan.md
    ├── decisions.md
    └── approvals.md
```

Artifacts are created as applicable to the current phase. Keep the toolkit revision pinned for the workflow; changes require explicit review. Never store credentials or sensitive customer data in workflow artifacts.

Example prompts for continuing:

- "Use shared-sdlc MCP. Resume the saved SDLC workflow in this repository. Verify state, artifacts, approvals and GitHub refs; report the next required action."
- "Implement the next approved ticket using the shared SDLC workflow."
- "I found a bug in staging. Use the shared SDLC workflow to triage and document it."
- "Verify the fix for issue #18 against its acceptance criteria."
- "Prepare the release-readiness assessment using the shared SDLC workflow."

Always retrieve the orchestrator and relevant upstream context. Do not assume previous approvals exist.

## MCP tool catalog

| Tools | Purpose |
| --- | --- |
| `list_skills`, `get_skill` | Discover and retrieve engineering procedures |
| `list_agents`, `get_agent` | Discover and retrieve specialist roles |
| `list_loops`, `get_loop` | Retrieve lifecycle steps and transitions |
| `get_template` | Retrieve project artifact templates |
| `get_standard` | Retrieve engineering standards |
| `get_model_policy` | Retrieve advisory model profiles |
| `get_workflow_contract` | Retrieve state, evidence and validation contracts |
| `get_local_validator` | Retrieve local validator source for review and installation |
| `get_catalog_version` | Identify the catalog revision |

The server also exposes the `start_sdlc` MCP prompt.

### Local validation

After reviewing the validator from the same trusted toolkit revision, install it in the project as `.sdlc/tools/check.py`. Example commands from the project root:

```bash
python .sdlc/tools/check.py check requirements
python .sdlc/tools/check.py check design
python .sdlc/tools/check.py check planning
python .sdlc/tools/check.py fingerprint
```

Run the checks at the appropriate workflow steps, not all at once before artifacts exist. See the [workflow contract](docs/workflow-contract.md) for all checks, test evidence, approval hashes, and rework rules.

## Repository structure

| Path | Contents |
| --- | --- |
| `skills/` | Portable engineering instructions |
| `agents/` | Specialist role definitions |
| `loops/` | Lifecycle loop definitions |
| `standards/`, `templates/`, `config/` | Engineering policies, artifact templates and model preferences |
| `validation/` | Local deterministic checks |
| `schemas/` | State and loop contracts |
| `server.py`, `catalog.py` | Read-only MCP catalog implementation |
| `docs/` | Workflow contract and workshop scope |

## Maintainers — local development and deployment

Participants using the hosted service can skip this section.

Python 3.11+:

```bash
git clone https://github.com/aurelajas/ai-sdlc.git
cd ai-sdlc
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
fastmcp run server.py:mcp --transport http --port 8000
```

For a local Docker smoke test:

```bash
docker build -t ai-sdlc .
docker run --rm -p 127.0.0.1:8080:8080 ai-sdlc
```

Connect MCP Inspector using Streamable HTTP at `http://127.0.0.1:8080/mcp`, list tools and retrieve `sdlc-orchestrator`. The included Dockerfile supports Google Cloud Run with container port 8080, stateless Streamable HTTP and the Cloud Run `PORT` environment variable. The local STDIO entry point remains available.

Prefer authenticated hosting. Public invocation should be limited to reviewed public workshop catalog content; never expose secrets or participant data. Set scaling limits and billing alerts, and disable public access when the workshop is finished. Verify the deployed catalog revision and live client compatibility before a workshop.

## Further reading

- [Workflow contract](docs/workflow-contract.md)
- [Workshop scope](docs/workshop-scope.md)
- [Model Context Protocol](https://modelcontextprotocol.io/)

---

**Better AI tools are only part of the equation. Better engineering processes make them work together.**
