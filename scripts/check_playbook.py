"""Verificação do playbook: estrutura, termos proibidos e links relativos.

Roda sem dependências externas (só biblioteca padrão), para que o CI seja barato e
não precise de credenciais. Falha com código 1 se algo estiver fora do padrão.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "README.md",
    "SECURITY.md",
    ".gitignore",
    ".env.example",
    "docs/ARCHITECTURE.md",
    "docs/INCIDENT_RESPONSE.md",
    "docs/SECURITY_MODEL.md",
    "docs/MATRIZ-RACI.md",
    "docs/REGULATORIO.md",
    "runbooks/01-deteccao-e-triagem.md",
    "runbooks/02-contencao.md",
    "runbooks/03-erradicacao-recuperacao.md",
    "runbooks/04-evidencia-e-forense.md",
    "runbooks/05-notificacao-lgpd.md",
    "runbooks/06-comunicacao.md",
    "runbooks/07-pos-incidente.md",
    "templates/registro-incidente.md",
    "templates/rca.md",
    "templates/comunicado-titulares.md",
    "templates/registro-anpd.md",
    "templates/checklist-evidencias.md",
    "checklists/pre-incidente.md",
    "checklists/durante.md",
    "checklists/depois.md",
    "metricas/README.md",
    "tabletop/01-vazamento-base-clientes.md",
    ".github/workflows/ci.yml",
]

# Construído em runtime para o próprio arquivo não conter o termo proibido.
FORBIDDEN = ["pin" + "pag", "pin" + " pag"]
CPF_RE = re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SKIP_PREFIXES = ("http://", "https://", "mailto:", "#", "tel:")


def markdown_files() -> list[Path]:
    return sorted(
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and ".venv" not in path.parts
    )


def check_required() -> list[str]:
    return [f"arquivo obrigatório ausente: {name}" for name in REQUIRED if not (ROOT / name).is_file()]


def check_forbidden(files: list[Path]) -> list[str]:
    errors: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        lowered = text.lower()
        for term in FORBIDDEN:
            if term in lowered:
                errors.append(f"{path.relative_to(ROOT)}: termo proibido encontrado")
        if CPF_RE.search(text):
            errors.append(f"{path.relative_to(ROOT)}: CPF com formato real encontrado")
    return errors


def check_links(files: list[Path]) -> tuple[list[str], int]:
    errors: list[str] = []
    checked = 0
    for path in files:
        in_fence = False
        for line in path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for raw_target in LINK_RE.findall(line):
                target = raw_target.strip().split(" ", 1)[0].strip("<>")
                if not target or target.startswith(SKIP_PREFIXES):
                    continue
                if target.startswith(("/", "\\")) or ":" in target.split("/", 1)[0]:
                    errors.append(
                        f"{path.relative_to(ROOT)}: link absoluto não permitido: {target}"
                    )
                    continue
                clean = unquote(target.split("#", 1)[0].split("?", 1)[0])
                if not clean:
                    continue
                checked += 1
                if not (path.parent / clean).exists():
                    errors.append(f"{path.relative_to(ROOT)}: link quebrado: {target}")
    return errors, checked


def main() -> int:
    files = markdown_files()
    errors = check_required()
    errors += check_forbidden(files)
    link_errors, links_checked = check_links(files)
    errors += link_errors

    print(f"arquivos markdown: {len(files)}")
    print(f"links relativos verificados: {links_checked}")
    if errors:
        print("\nFalhas:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("estrutura, termos e links: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
