# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versão segue SemVer:
MAJOR quando uma regra de marca muda (cor, fonte, logo), MINOR quando entra conteúdo novo
(layout, componente, template), PATCH para correções de texto.

## [Não lançado]

### Adicionado
- Guia visual de uso (`index.html`, publicado pelo GitHub Pages).
- Instalação por prompt: o membro cola um texto no agente, que segue o `INSTALL.md`.
- `INSTALL.md` com os passos para Claude Code, agentes com pasta de skills, agentes sem
  skills e agentes sem terminal.

### Mudado
- Os zips de `dist/` passam a ser versionados, para baixar direto do GitHub.

## [1.0.0] - 2026-12-18

### Adicionado
- Skill `elab-marca`: guia de marca para agentes dividido em referências por tema
  (voz, cores e tipografia, logo e grafismos, web, decks, sub-marcas, checklist).
- Skill `elab-revisao-marca`: auditoria de peças contra a marca, com verificador automático
  (`scripts/check_brand.py`).
- Assets: logo vetorizado a partir do PNG oficial do Canva (dez/2026), tokens em CSS,
  Tailwind v3/v4 e JSON (W3C DTCG), templates de landing page e deck HTML.
- Brand Book v1.0 (`brandbook/elab-brandbook.html`).

### Pendente
- Definir o selo oficial: Volt com traço Tinta (guia) ou branco sobre círculo preto (Canva).
- Vetorizar o wordmark "eLab / USP" (hoje aproximado com Montserrat 800).
