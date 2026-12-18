#!/usr/bin/env python3
"""Verificador automático da marca eLab USP.

Varre arquivos de código e texto atrás das violações que dá para pegar sem olhar a peça:
cores proibidas ou fora da paleta, fontes fora do sistema, grafia errada de "eLab",
sombras e gradientes decorativos, texto justificado e itens de acessibilidade básicos.

Uso:
    python check_brand.py <arquivo-ou-pasta> [...] [--json]

Saída: lista de achados por arquivo, com linha e severidade.
  ERRO   = quebra uma regra inegociável do guia (seção 0 / 3.4 / 2.5).
  AVISO  = provável problema; confira na peça antes de corrigir.
Código de saída 1 se houver algum ERRO, 0 caso contrário. Só usa a biblioteca padrão.

Para citar de propósito algo proibido (ex.: um diagnóstico que mostra a cor legada), marque a
linha com o comentário `brand-check: ignore`, ou o arquivo inteiro com `brand-check: ignore-file`.
"""
from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass, asdict

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx",
        ".vue", ".svelte", ".astro", ".md", ".mdx", ".svg", ".json", ".txt"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "coverage", "__pycache__", "vendor"}

# Paleta permitida (seções 3.1, 3.2, 3.3), em minúsculas, sem '#'.
PALETTE = {
    "141313", "c6ff34", "8c52ff", "f1f1f1",                     # core
    "1d1c1c", "2a2929", "0f0e0e", "9a9898", "d4ff66", "b3eb1f",  # interface
    "7a3ff0", "6c2fe6", "5f24d4", "252736",
    "34d399", "38bdf8", "f59e0b", "ec4899",                     # semânticas
    "fff", "ffffff",  # branco aparece em máscaras SVG; vira aviso só se usado como cor de texto (não checado)
}
FORBIDDEN = {
    "000": "preto puro: use Tinta #141313",
    "000000": "preto puro: use Tinta #141313",
    "b8ff00": "verde legado: use Volt #C6FF34",
    "6a1fac": "roxo legado (2,1:1 sobre Tinta): use Violeta #8C52FF ou Violeta-UI #7A3FF0",
    "e8e53a": "amarelo da era antiga",
    "f37021": "laranja do Mete Marcha antigo",
    "f37221": "laranja do Mete Marcha antigo",
    "121212": "quase-preto fora da paleta: use Tinta #141313",
}
FONT_OK = {"heading now", "archivo", "archivo black", "archivo narrow", "bebas neue", "montserrat",
           "system-ui", "-apple-system", "segoe ui", "sans-serif", "impact", "inherit", "initial",
           "var", "monospace", "ui-monospace", "currentcolor"}
FONT_BAD = ["Inter", "Roboto", "Poppins", "DM Sans", "Open Sans", "Lato", "Arial", "Helvetica",
            "Nunito", "Raleway", "Oswald", "Playfair Display", "Times New Roman", "Comic Sans"]

HEX_RE = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
SPELL_RE = re.compile(r"(?<![\w./-])(Elab|ELab|E-lab|E-Lab|e-Lab|e-lab|elab)(?=[\s.,;:!?)\"'»”]|$)")
HACKATON_RE = re.compile(r"\bhackaton", re.IGNORECASE)
SHADOW_RE = re.compile(r"box-shadow\s*:\s*(?!none|0\s+0\s+0\s+3px\s+rgba\(198,\s*255,\s*52)", re.IGNORECASE)
TEXT_SHADOW_RE = re.compile(r"text-shadow\s*:\s*(?!none)", re.IGNORECASE)
TW_SHADOW_RE = re.compile(r"(?<![\w-])(shadow-(sm|md|lg|xl|2xl|inner)|drop-shadow(-\w+)?)(?![\w-])")
GRADIENT_RE = re.compile(r"(linear|conic)-gradient\(", re.IGNORECASE)
TW_GRADIENT_RE = re.compile(r"(?<![\w-])bg-gradient-to-\w+")
JUSTIFY_RE = re.compile(r"text-align\s*:\s*justify|(?<![\w-])text-justify(?![\w-])", re.IGNORECASE)
FONT_FAMILY_RE = re.compile(r"font-family\s*:\s*([^;}{]+)", re.IGNORECASE)
HTML_LANG_RE = re.compile(r"<html(?![^>]*\blang=)", re.IGNORECASE)
IMG_NO_ALT_RE = re.compile(r"<img(?![^>]*\balt=)[^>]*>", re.IGNORECASE)
URL_OR_PATH_RE = re.compile(r"(https?://\S+|[\w./-]*elab[\w./-]*\.(?:svg|png|css|js|json|html|md))", re.IGNORECASE)


@dataclass
class Finding:
    file: str
    line: int
    severity: str
    rule: str
    message: str
    excerpt: str


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            for f in files:
                if os.path.splitext(f)[1].lower() in EXTS:
                    yield os.path.join(root, f)


def check_text(path: str, text: str) -> list[Finding]:
    out: list[Finding] = []
    ext = os.path.splitext(path)[1].lower()
    is_code = ext not in {".md", ".txt"}
    in_code_fence = False

    def add(n, sev, rule, msg, line):
        out.append(Finding(path, n, sev, rule, msg, line.strip()[:160]))

    if "brand-check: ignore-file" in text:
        return out
    for n, line in enumerate(text.splitlines(), 1):
        if ext in {".md", ".mdx"} and line.lstrip().startswith("```"):
            in_code_fence = not in_code_fence
        if "brand-check: ignore" in line:
            continue

        # cores
        for m in HEX_RE.finditer(line):
            h = m.group(1).lower()
            if len(h) == 8:
                h = h[:6]
            elif len(h) == 4:
                h = h[:3]
            if h in FORBIDDEN:
                add(n, "ERRO", "cor-proibida", f"#{m.group(1)}: {FORBIDDEN[h]} (seção 3.4)", line)
            elif h not in PALETTE and (is_code or in_code_fence):
                add(n, "AVISO", "cor-fora-da-paleta", f"#{m.group(1)} não está nos tokens da seção 3", line)

        # grafia (só em texto, não em URLs, caminhos ou identificadores de código)
        prose = URL_OR_PATH_RE.sub("", line)
        for m in SPELL_RE.finditer(prose):
            add(n, "ERRO", "grafia", f"'{m.group(1)}': escreva 'eLab' (seção 2.5)", line)
        if HACKATON_RE.search(prose):
            add(n, "ERRO", "grafia", "'hackaton': o certo é 'hackathon' (seção 2.5)", line)

        if not (is_code or in_code_fence):
            continue

        # fontes
        for m in FONT_FAMILY_RE.finditer(line):
            fams = [f.strip().strip("'\"").lower() for f in m.group(1).split(",")]
            for f in fams:
                if f and not f.startswith("var(") and f not in FONT_OK:
                    add(n, "ERRO", "fonte", f"fonte '{f}' fora do sistema (Archivo/Heading Now, Bebas Neue, Montserrat)", line)
        for bad in FONT_BAD:
            if re.search(rf"(fonts\.googleapis\.com[^\"']*family={re.escape(bad).replace(' ', '[+ ]')}\b|[\"']{re.escape(bad)}[\"'])", line):
                add(n, "ERRO", "fonte", f"fonte '{bad}' carregada ou declarada (seção 4.1)", line)

        # efeitos
        if SHADOW_RE.search(line) or TW_SHADOW_RE.search(line):
            add(n, "AVISO", "sombra", "sombra encontrada: só a de foco é permitida (seção 6.4)", line)
        if TEXT_SHADOW_RE.search(line):
            add(n, "ERRO", "sombra", "text-shadow/glow é proibido (seção 0, regra 8)", line)
        if GRADIENT_RE.search(line) or TW_GRADIENT_RE.search(line):
            add(n, "AVISO", "gradiente", "gradiente: só é permitido na retícula/halftone (seção 7.6)", line)
        if JUSTIFY_RE.search(line):
            add(n, "ERRO", "justificado", "texto justificado é proibido (seção 15.2)", line)
        if re.search(r"backdrop-filter", line, re.IGNORECASE) and "rgba(20,19,19" not in line.replace(" ", ""):
            add(n, "AVISO", "glass", "backdrop-filter fora do header sticky pode virar glassmorphism (seção 0, regra 8)", line)

    if ext in {".html", ".htm"}:
        if HTML_LANG_RE.search(text):
            out.append(Finding(path, 1, "ERRO", "a11y", "<html> sem lang=\"pt-BR\" (seção 10)", ""))
        for m in IMG_NO_ALT_RE.finditer(text):
            ln = text.count("\n", 0, m.start()) + 1
            out.append(Finding(path, ln, "ERRO", "a11y", "<img> sem alt (seção 8.15)", m.group(0)[:160]))
        h1 = len(re.findall(r"<h1[\s>]", text, re.IGNORECASE))
        if h1 > 1:
            out.append(Finding(path, 1, "AVISO", "a11y", f"{h1} <h1> na página: use só um (seção 10)", ""))
    return out


def main(argv):
    as_json = "--json" in argv
    paths = [a for a in argv if a != "--json"]
    if not paths:
        print(__doc__)
        return 2
    findings: list[Finding] = []
    count = 0
    for f in iter_files(paths):
        try:
            text = open(f, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        count += 1
        findings += check_text(f, text)

    if as_json:
        print(json.dumps([asdict(x) for x in findings], ensure_ascii=False, indent=1))
    else:
        cur = None
        for x in sorted(findings, key=lambda x: (x.file, x.line)):
            if x.file != cur:
                cur = x.file
                print(f"\n{cur}")
            print(f"  {x.line:>5}  {x.severity:<5}  [{x.rule}] {x.message}")
            if x.excerpt:
                print(f"         {x.excerpt}")
        e = sum(1 for x in findings if x.severity == "ERRO")
        w = len(findings) - e
        print(f"\n{count} arquivo(s) verificado(s): {e} erro(s), {w} aviso(s).")
        if not findings:
            print("Nada encontrado. Siga para a revisão manual (references/checklist.md).")
    return 1 if any(x.severity == "ERRO" for x in findings) else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
