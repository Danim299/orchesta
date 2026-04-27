# Orchesta

A company-structured skill suite for Claude Code and Claude Desktop. Each department has specialized AI agents — from HR and Legal to IT and Finance — each with a defined role, responsibilities, and escalation paths.

## What it is

Orchesta organizes Claude Code skills as a company. Instead of a single general-purpose assistant, you get a set of focused agents: a Cybersecurity analyst, a Labor Relations specialist, a Treasury manager, a Data Protection Officer, and 32 more — each operating within the scope of their role and knowing when to involve other departments.

There are two ways to use Orchesta:

- **Console UI** — interactive menu that launches a dedicated Claude Code session for a selected role
- **npm CLI** — install any skill directly into an existing project with a single command

## Install a skill into your project

```bash
npx orchesta add it/software-engineering
```

This fetches the skill from GitHub and writes it as `CLAUDE.md` in your current directory. Claude Code reads it automatically on the next session.

List all available skills:

```bash
npx orchesta list
```

Requires Node.js 18 or higher.

## Console UI

### Requirements

- Python 3.10 or higher
- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated

### Installation

```bash
git clone https://github.com/Danim299/orchesta.git
cd orchesta
pip install -r requirements.txt
```

### Usage

```bash
python main.py
```

Use the arrow keys to navigate. The main menu offers three actions:

- **Start new session** — select a department and role, opens a new terminal window with Claude Code running that agent
- **Install skill to project** — select a role, enter a project directory, writes the skill as `CLAUDE.md` there
- **View sessions** — shows all sessions started in this run with their current status

Each session launched from the UI runs in an isolated temporary directory with the role's skill loaded as `CLAUDE.md`.

## Departments and roles

### General Direction
| Role | Skill file |
|---|---|
| General Director | `skills/general-director.md` |

### Human Resources
| Role | Skill file |
|---|---|
| HR Director | `skills/hr/hr-director.md` |
| Recruitment & Selection | `skills/hr/recruitment.md` |
| Personnel Administration | `skills/hr/personnel-admin.md` |
| Training & Development | `skills/hr/training-development.md` |
| Labor Relations | `skills/hr/labor-relations.md` |
| Risk Prevention | `skills/hr/risk-prevention.md` |
| Compensation & Benefits | `skills/hr/compensation.md` |
| Culture & Engagement | `skills/hr/culture-engagement.md` |
| People Analytics | `skills/hr/people-analytics.md` |

### Information Technology
| Role | Skill file |
|---|---|
| IT Director | `skills/it/it-director.md` |
| Infrastructure & Cloud | `skills/it/infrastructure-cloud.md` |
| DevOps & Platform | `skills/it/devops-platform.md` |
| Software Engineering | `skills/it/software-engineering.md` |
| Architecture & Standards | `skills/it/architecture-standards.md` |
| Cybersecurity | `skills/it/cybersecurity.md` |
| Data & AI | `skills/it/data-ai.md` |
| IT Support & Operations | `skills/it/it-support-operations.md` |

### Finance
| Role | Skill file |
|---|---|
| Finance Director | `skills/finance/finance-director.md` |
| Accounting | `skills/finance/accounting.md` |
| Treasury | `skills/finance/treasury.md` |
| FP&A | `skills/finance/fpa.md` |
| Tax | `skills/finance/tax.md` |
| Management Control | `skills/finance/management-control.md` |
| Audit | `skills/finance/audit.md` |
| Compliance & Financial Risk | `skills/finance/compliance-risk.md` |
| Billing & Accounts | `skills/finance/billing-accounts.md` |

### Legal
| Role | Skill file |
|---|---|
| Legal Director | `skills/legal/legal-director.md` |
| Legal Counsel | `skills/legal/legal-counsel.md` |
| Legal Tech | `skills/legal/legal-tech.md` |
| Compliance | `skills/legal/compliance.md` |
| Contracts | `skills/legal/contracts.md` |
| Data Protection (GDPR) | `skills/legal/data-protection.md` |
| Intellectual Property | `skills/legal/intellectual-property.md` |
| Litigation | `skills/legal/litigation.md` |
| Legal Analytics | `skills/legal/legal-analytics.md` |

## Skill format

Each skill is a Markdown file with YAML frontmatter:

```markdown
---
name: role-slug
description: Use when... (trigger phrases for Claude Code's skill picker)
---

# Role Title

## Philosophy
Core principle that drives this role's decisions.

## Workflow
Step-by-step process with checklists and escalation paths.
```

The format follows the conventions from [mattpocock/skills](https://github.com/mattpocock/skills): trigger-phrase descriptions, numbered workflows, checklists, and `Ask:` prompts for clarification points.

## Contributing

Contributions are welcome. If you want to add a new department, extend an existing skill, or improve the UI:

1. Fork the repository
2. Create a branch for your change
3. Follow the existing skill format (frontmatter + H1 + Philosophy + numbered workflows)
4. If you add or remove a skill file, update the `SKILLS` array in `bin/orchesta.js` to match
5. Open a pull request with a clear description of what the skill adds and why

All pull requests run the CI pipeline automatically. Run the validators locally before opening a PR:

```bash
python scripts/validate_skills.py
node scripts/validate_cli.js
```

`validate_skills.py` checks that every `.md` file under `skills/` has valid frontmatter and an H1 title. `validate_cli.js` checks that the `SKILLS` array in `bin/orchesta.js` is in sync with the files on disk.

## Project structure

```
orchesta/
├── main.py
├── requirements.txt
├── package.json
├── bin/
│   └── orchesta.js
├── scripts/
│   ├── validate_skills.py
│   └── validate_cli.js
├── .github/
│   └── workflows/
│       └── ci.yml
└── skills/
    ├── general-director.md
    ├── hr/
    ├── it/
    ├── finance/
    └── legal/
```

## License

MIT
