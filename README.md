# Orchesta

A company-structured skill suite for Claude Code and Claude Desktop. Each department has specialized AI agents — from HR and Legal to IT and Finance — each with a defined role, responsibilities, and escalation paths.

## What it is

Orchesta organizes Claude Code skills as a company. Instead of a single general-purpose assistant, you get a set of focused agents: a Cybersecurity analyst, a Labor Relations specialist, a Treasury manager, a Data Protection Officer, and 32 more — each operating within the scope of their role and knowing when to involve other departments.

A console UI lets you select the department and role you want to work with and launches a dedicated Claude Code session for it. Multiple sessions can run in parallel.

## How it works

1. Run `python main.py`
2. Select a department and a role from the interactive menu
3. A new terminal window opens with Claude Code running in a session pre-loaded with that role's skill
4. Talk to the agent — it operates as that role, with its defined responsibilities and escalation paths
5. Go back to the Orchesta menu and start additional sessions in parallel if needed

Each session is isolated: it runs in its own temporary directory with the role's skill loaded as `CLAUDE.md`. Claude Code reads this automatically on startup.

## Requirements

- Python 3.10 or higher
- [Claude Code CLI](https://docs.anthropic.com/en/docs/claude-code) installed and authenticated

## Installation

```bash
git clone https://github.com/Danim299/orchesta.git
cd orchesta
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Use the arrow keys to navigate. Select a department, then a role. Each selection opens a new terminal window with that agent ready to work.

To view all running sessions, choose "View sessions" from the main menu.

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

Skills can also be used manually within any Claude Code session:

```
/role-slug
```

## Contributing

Contributions are welcome. If you want to add a new department, extend an existing skill, or improve the UI:

1. Fork the repository
2. Create a branch for your change
3. Follow the existing skill format (frontmatter + H1 + Philosophy + numbered workflows)
4. Open a pull request with a clear description of what the skill adds and why

All pull requests run the CI pipeline automatically. The skill validator checks that every `.md` file under `skills/` has valid frontmatter with `name` and `description` fields, and an H1 title. You can run it locally before opening a PR:

```bash
python scripts/validate_skills.py
```

## Project structure

```
orchesta/
├── main.py
├── requirements.txt
├── scripts/
│   └── validate_skills.py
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
