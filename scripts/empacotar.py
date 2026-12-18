#!/usr/bin/env python3
"""Gera um .zip por skill em dist/, pronto para enviar ao claude.ai (Configurações > Capabilities > Skills)
ou copiar para a pasta de skills de outro agente.

No repositório, as duas skills compartilham arquivos (as referências moram em elab-marca e o
verificador em elab-revisao-marca). Cada pacote avulso recebe uma cópia do que precisa, para
funcionar sozinho.

Uso: python scripts/empacotar.py
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
DIST = ROOT / "dist"

EXTRAS = {
    # skill -> [(origem relativa a skills/, destino dentro do pacote)]
    "elab-marca": [("elab-revisao-marca/scripts/check_brand.py", "scripts/check_brand.py")],
    "elab-revisao-marca": [(f"elab-marca/references/{p.name}", f"references/{p.name}")
                           for p in sorted((SKILLS / "elab-marca/references").glob("*.md"))],
}


def build(name: str) -> pathlib.Path:
    src = SKILLS / name
    DIST.mkdir(exist_ok=True)
    out = DIST / f"{name}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(src.rglob("*")):
            if f.is_file() and "__pycache__" not in f.parts:
                z.write(f, f"{name}/{f.relative_to(src).as_posix()}")
        for rel, dest in EXTRAS.get(name, []):
            z.write(SKILLS / rel, f"{name}/{dest}")
    return out


if __name__ == "__main__":
    for d in sorted(SKILLS.iterdir()):
        if (d / "SKILL.md").exists():
            p = build(d.name)
            print(f"{p.relative_to(ROOT)}  ({p.stat().st_size // 1024} KB)")
