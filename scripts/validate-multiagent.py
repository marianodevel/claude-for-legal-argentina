#!/usr/bin/env python3
"""Valida la adaptación multi-agente y los perfiles de Santa Cruz."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []


def err(msg: str) -> None:
    ERRORS.append(msg)
    print(f"[ERROR] {msg}")


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fm_block = text[4:end]
    data: dict[str, str] = {}
    cur_key = None
    for line in fm_block.splitlines():
        if re.match(r"^[a-zA-Z_-]+:\s*", line):
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip()
            cur_key = k
            data[k] = "" if v in (">-", ">", "|", "|-") else v
        elif cur_key and line.startswith(("  ", "\t")):
            data[cur_key] = (data[cur_key] + " " + line.strip()).strip()
    return data


def check_ar_paths(path: Path, text: str) -> None:
    # Ignora placeholders con <> o wildcards *
    refs = set(re.findall(r"argentina/[A-Za-z0-9_./-]+(?:\.md|\.json|\.yaml)", text))
    for ref in sorted(refs):
        if "legal.local.md" in ref or "<" in ref or "*" in ref or "_PROVINCIA_" in ref:
            continue
        target = ROOT / ref
        if not target.exists():
            err(f"{path.relative_to(ROOT)} referencia ruta inexistente: {ref}")


def main() -> int:
    # 1. AGENTS.md limits
    for rel in ("AGENTS.md", "argentina/AGENTS.md"):
        p = ROOT / rel
        if not p.exists():
            err(f"Falta {rel}")
            continue
        sz = p.stat().st_size
        if sz >= 24000:
            err(f"{rel} supera el límite de 24,000 bytes ({sz})")
        else:
            print(f"[OK] {rel}: {sz} bytes")
        check_ar_paths(p, p.read_text(encoding="utf-8"))

    # 2. JSON configs
    for rel in ("opencode.json", ".agents/skills.json", ".agents/mcp_config.example.json"):
        p = ROOT / rel
        if not p.exists():
            err(f"Falta {rel}")
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
            print(f"[OK] JSON válido: {rel}")
        except json.JSONDecodeError as e:
            err(f"JSON inválido en {rel}: {e}")

    # 3. Skills collision check (.agents/skills + .agents/skills.json)
    active_names: dict[str, str] = {}
    ar_skills_dir = ROOT / ".agents" / "skills"
    if ar_skills_dir.is_dir():
        for sd in sorted(ar_skills_dir.iterdir()):
            if not sd.is_dir():
                continue
            sm = sd / "SKILL.md"
            if not sm.exists():
                err(f"Falta SKILL.md en {sd.relative_to(ROOT)}")
                continue
            txt = sm.read_text(encoding="utf-8")
            fm = parse_frontmatter(txt)
            if not fm:
                err(f"Frontmatter YAML faltante o inválido en {sm.relative_to(ROOT)}")
            else:
                if fm.get("name") != sd.name:
                    err(f"{sm.relative_to(ROOT)}: name='{fm.get('name')}' != carpeta '{sd.name}'")
                if not fm.get("description"):
                    err(f"{sm.relative_to(ROOT)}: description vacío")
            check_ar_paths(sm, txt)
            if sd.name in active_names:
                err(f"Colisión de skill '{sd.name}' entre {active_names[sd.name]} y {sd.relative_to(ROOT)}")
            active_names[sd.name] = str(sd.relative_to(ROOT))
        print(f"[OK] Wrappers argentinos en .agents/skills/: {sum(1 for v in active_names.values() if v.startswith('.agents'))}")

    sj = ROOT / ".agents" / "skills.json"
    if sj.exists():
        cfg = json.loads(sj.read_text(encoding="utf-8"))
        upstream_count = 0
        for entry in cfg.get("entries", []):
            ep = ROOT / entry["path"]
            if not ep.is_dir():
                err(f".agents/skills.json apunta a directorio inexistente: {entry['path']}")
                continue
            excl = set(entry.get("exclude", []))
            for sd in sorted(ep.iterdir()):
                if not sd.is_dir() or not (sd / "SKILL.md").exists():
                    continue
                if sd.name in excl:
                    continue
                if sd.name in active_names:
                    err(f"Colisión de skill '{sd.name}': {active_names[sd.name]} vs {sd.relative_to(ROOT)}")
                active_names[sd.name] = str(sd.relative_to(ROOT))
                upstream_count += 1
        print(f"[OK] Skills upstream activas en .agents/skills.json: {upstream_count} (total sin colisiones: {len(active_names)})")

    # 4. OpenCode commands & agents
    for sub, expected_min in ((".opencode/commands", 13), (".opencode/agents", 3)):
        d = ROOT / sub
        if not d.is_dir():
            err(f"Falta directorio {sub}")
            continue
        files = sorted(d.glob("*.md"))
        if len(files) < expected_min:
            err(f"{sub}: se esperaban >= {expected_min} archivos, hay {len(files)}")
        for f in files:
            txt = f.read_text(encoding="utf-8")
            fm = parse_frontmatter(txt)
            if not fm or not fm.get("description"):
                err(f"Frontmatter/description inválido en {f.relative_to(ROOT)}")
            check_ar_paths(f, txt)
        print(f"[OK] {sub}: {len(files)} archivos válidos")

    # 5. Santa Cruz profiles check + tag counts
    sc_files = [
        "argentina/santacruz-CLAUDE.md",
        "argentina/santacruz/plazos-santacruz-SKILL.md",
        "argentina/administrativo/administrativo-SANTACRUZ-CLAUDE.md",
        "argentina/santacruz/contrataciones-santacruz-CLAUDE.md",
        "argentina/santacruz/empleo-publico-santacruz-CLAUDE.md",
        "argentina/santacruz/tributario-santacruz-CLAUDE.md",
        "argentina/santacruz/energia-mineria-ambiente-santacruz-CLAUDE.md",
        "argentina/santacruz/educacion-santacruz-CLAUDE.md",
        "argentina/santacruz/salud-obra-social-santacruz-CLAUDE.md",
        "argentina/santacruz/laboral-santacruz-CLAUDE.md",
        "argentina/santacruz/penal-santacruz-CLAUDE.md",
        "argentina/santacruz/previsional-santacruz-CLAUDE.md",
        "argentina/santacruz/familia-santacruz-CLAUDE.md",
    ]
    print("\n--- Inventario de perfiles Santa Cruz ---")
    for rel in sc_files:
        p = ROOT / rel
        if not p.exists():
            err(f"Falta perfil Santa Cruz: {rel}")
            continue
        txt = p.read_text(encoding="utf-8")
        c_ok = txt.count("[CONFIRMADO]")
        c_ver = txt.count("[A VERIFICAR]")
        c_pen = txt.count("[PENDIENTE]")
        c_comp = txt.count("[COMPLETAR")
        note = ""
        if c_comp:
            if rel.endswith("administrativo-SANTACRUZ-CLAUDE.md"):
                note = f" (Bloque 0 usuario: {c_comp} [COMPLETAR])"
            else:
                err(f"Hay {c_comp} [COMPLETAR] inesperados en {rel}")
        check_ar_paths(p, txt)
        print(f"  {rel}: {p.stat().st_size:,} B | [CONFIRMADO]={c_ok}, [A VERIFICAR]={c_ver}, [PENDIENTE]={c_pen}{note}")

    if ERRORS:
        print(f"\nFALLÓ con {len(ERRORS)} error(es).")
        return 1
    print("\nVALIDACIÓN MULTI-AGENTE EXITOSA (0 errores).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
