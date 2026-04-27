#!/usr/bin/env python3
"""
Orchesta - Console UI for Claude Code / Claude Desktop
"""
import os
import re
import platform
import subprocess
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

import questionary
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()
SKILLS_DIR = Path(__file__).parent / "skills"

DEPARTMENTS: dict[str, dict] = {
    "general": {
        "label": "General Director",
        "skill": "general-director",
        "roles": {},
    },
    "hr": {
        "label": "Human Resources",
        "skill": "hr/hr-director",
        "roles": {
            "HR Director": "hr/hr-director",
            "Recruitment & Selection": "hr/recruitment",
            "Personnel Administration": "hr/personnel-admin",
            "Training & Development": "hr/training-development",
            "Labor Relations": "hr/labor-relations",
            "Risk Prevention": "hr/risk-prevention",
            "Compensation & Benefits": "hr/compensation",
            "Culture & Engagement": "hr/culture-engagement",
            "People Analytics": "hr/people-analytics",
        },
    },
    "it": {
        "label": "Information Technology",
        "skill": "it/it-director",
        "roles": {
            "IT Director": "it/it-director",
            "Infrastructure & Cloud": "it/infrastructure-cloud",
            "DevOps & Platform": "it/devops-platform",
            "Software Engineering": "it/software-engineering",
            "Architecture & Standards": "it/architecture-standards",
            "Cybersecurity": "it/cybersecurity",
            "Data & AI": "it/data-ai",
            "IT Support & Operations": "it/it-support-operations",
        },
    },
    "finance": {
        "label": "Finance",
        "skill": "finance/finance-director",
        "roles": {
            "Finance Director": "finance/finance-director",
            "Accounting": "finance/accounting",
            "Treasury": "finance/treasury",
            "FP&A": "finance/fpa",
            "Tax": "finance/tax",
            "Management Control": "finance/management-control",
            "Audit": "finance/audit",
            "Compliance & Financial Risk": "finance/compliance-risk",
            "Billing & Accounts": "finance/billing-accounts",
        },
    },
    "legal": {
        "label": "Legal",
        "skill": "legal/legal-director",
        "roles": {
            "Legal Director": "legal/legal-director",
            "Legal Counsel": "legal/legal-counsel",
            "Legal Tech": "legal/legal-tech",
            "Compliance": "legal/compliance",
            "Contracts": "legal/contracts",
            "Data Protection (GDPR)": "legal/data-protection",
            "Intellectual Property": "legal/intellectual-property",
            "Litigation": "legal/litigation",
            "Legal Analytics": "legal/legal-analytics",
        },
    },
}


@dataclass
class Session:
    department: str
    role: str
    skill_path: str
    process: Optional[subprocess.Popen] = None

    @property
    def status(self) -> str:
        if self.process is None:
            return "pending"
        if self.process.poll() is None:
            return "running"
        return "ended"


sessions: list[Session] = []


def strip_frontmatter(content: str) -> str:
    if content.startswith("---"):
        match = re.match(r"^---\n.*?\n---\n", content, re.DOTALL)
        if match:
            return content[match.end():].strip()
    return content.strip()


def select_skill() -> Optional[tuple[str, str, str]]:
    """Returns (dept_label, role_name, skill_path) or None if cancelled."""
    dept_choices = [
        questionary.Choice(title=v["label"], value=k) for k, v in DEPARTMENTS.items()
    ]
    dept_key = questionary.select("Select department:", choices=dept_choices).ask()
    if dept_key is None:
        return None

    dept = DEPARTMENTS[dept_key]

    if not dept["roles"]:
        return dept["label"], dept["label"], dept["skill"]

    role_name = questionary.select(
        f"Select role in {dept['label']}:",
        choices=list(dept["roles"].keys()),
    ).ask()
    if role_name is None:
        return None

    return dept["label"], role_name, dept["roles"][role_name]


def open_session(skill_path: str) -> Optional[subprocess.Popen]:
    skill_file = SKILLS_DIR / f"{skill_path}.md"
    if not skill_file.exists():
        console.print(f"[red]Skill file not found: {skill_file}[/red]")
        return None

    content = strip_frontmatter(skill_file.read_text(encoding="utf-8"))
    session_dir = Path(tempfile.mkdtemp(prefix="orchesta_"))
    (session_dir / "CLAUDE.md").write_text(content, encoding="utf-8")

    system = platform.system()
    try:
        if system == "Windows":
            proc = subprocess.Popen(
                ["cmd", "/c", "start", "cmd", "/k",
                 f'cd /d "{session_dir}" && claude'],
            )
        elif system == "Darwin":
            script = (
                f'tell application "Terminal" to do script '
                f'"cd \\"{session_dir}\\" && claude"'
            )
            proc = subprocess.Popen(["osascript", "-e", script])
        else:
            term = os.environ.get("TERMINAL", "x-terminal-emulator")
            proc = subprocess.Popen(
                [term, "-e", f'bash -c "cd \\"{session_dir}\\" && claude"']
            )
        return proc
    except Exception as exc:
        console.print(f"[red]Failed to launch session: {exc}[/red]")
        return None


def show_sessions() -> None:
    if not sessions:
        console.print("[dim]No active sessions.[/dim]")
        return

    table = Table(show_header=True, header_style="bold blue")
    table.add_column("#", style="dim", width=4)
    table.add_column("Department", style="cyan")
    table.add_column("Role", style="green")
    table.add_column("Status")

    for i, s in enumerate(sessions, 1):
        color = "green" if s.status == "running" else "dim"
        table.add_row(str(i), s.department, s.role, f"[{color}]{s.status}[/{color}]")

    console.print(table)


def start_session() -> None:
    result = select_skill()
    if result is None:
        return
    dept_label, role_name, skill_path = result
    proc = open_session(skill_path)
    sessions.append(
        Session(department=dept_label, role=role_name, skill_path=skill_path, process=proc)
    )
    console.print(f"[green]Session launched: {dept_label} / {role_name}[/green]")


def install_skill() -> None:
    result = select_skill()
    if result is None:
        return
    dept_label, role_name, skill_path = result

    project_path_str = questionary.text(
        "Project directory:",
        default=str(Path.cwd()),
    ).ask()
    if project_path_str is None:
        return

    project_path = Path(project_path_str).expanduser().resolve()
    if not project_path.is_dir():
        console.print(f"[red]Directory not found: {project_path}[/red]")
        return

    target = project_path / "CLAUDE.md"
    if target.exists():
        overwrite = questionary.confirm(
            f"CLAUDE.md already exists in {project_path}. Overwrite?"
        ).ask()
        if not overwrite:
            return

    skill_file = SKILLS_DIR / f"{skill_path}.md"
    content = strip_frontmatter(skill_file.read_text(encoding="utf-8"))
    target.write_text(content, encoding="utf-8")
    console.print(f"[green]Installed {dept_label} / {role_name} -> {target}[/green]")


def main() -> None:
    console.print(
        Panel(
            Text.from_markup(
                "[bold white]Orchesta[/bold white]\n"
                "[dim]Department Console for Claude Code / Claude Desktop[/dim]"
            ),
            border_style="blue",
            padding=(1, 4),
        )
    )

    while True:
        action = questionary.select(
            "Action:",
            choices=[
                questionary.Choice("Start new session", value="new"),
                questionary.Choice("Install skill to project", value="install"),
                questionary.Choice("View sessions", value="view"),
                questionary.Choice("Exit", value="exit"),
            ],
        ).ask()

        if action is None or action == "exit":
            break
        elif action == "new":
            start_session()
        elif action == "install":
            install_skill()
        elif action == "view":
            show_sessions()

        console.print()


if __name__ == "__main__":
    main()
