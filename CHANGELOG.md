# Changelog

Formato: [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Versão segue SemVer:
MAJOR quando uma regra de marca muda (cor, fonte, logo), MINOR quando entra conteúdo novo
(layout, componente, template), PATCH para correções de texto.

## [Não lançado]

## [1.1.0] - 2026-12-20

### Adicionado
- Lockups do logo (selo + "eLab / USP" com o texto em curvas) em três versões: preto com fundo
  branco (`elab-logo-tinta-sobre-papel.svg`), branco com fundo preto
  (`elab-logo-papel-sobre-tinta.svg`) e preto com fundo Volt (`elab-logo-tinta-sobre-volt.svg`),
  com PNGs de 3000 px em `assets/logo/png/`.
- `scripts/gerar_logos.py`, que regera os lockups a partir da Montserrat variável.
- Variação monocromática sobre Tinta (círculo Papel, traço Tinta) na tabela 5.3.
- Guia visual de uso (`index.html`, publicado pelo GitHub Pages).
- Instalação por prompt: o membro cola um texto no agente, que segue o `INSTALL.md`.
- `INSTALL.md` com os passos para Claude Code, agentes com pasta de skills, agentes sem
  skills e agentes sem terminal.

### Resolvido
- Selo oficial: círculo Volt com traço Tinta.
- Wordmark "eLab / USP" vetorizado (Montserrat 800/400 convertida em curvas, mesma composição do lockup web).
- Logo em alta: os lockups são vetoriais e têm exportação em PNG de alta resolução. A lâmpada continua
  sendo a reconstrução do PNG do Canva; o arquivo do designer, se aparecer, só refina a geometria.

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
