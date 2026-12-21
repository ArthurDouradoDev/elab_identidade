---
name: elab-marca
description: Identidade visual e verbal do eLab USP (Laboratório de Empreendedorismo da USP). Use sempre que for criar, editar ou estilizar qualquer coisa do eLab ou de um programa dele (Uspreendedores, Mete Marcha, Lidere, Catálise, eLab Academy, eLab Carreiras, eLabômetro, Portal eLab, Prisma, Agilize) - site, landing page, dashboard, componente, deck, slides (HTML, Google Slides, PowerPoint, Canva), post, carrossel, banner, e-mail, edital, texto de inscrição, microcopy ou qualquer peça com a marca. Também use quando pedirem cores, fontes, logo, tokens, Tailwind ou tom de voz do eLab. Triggers - "eLab", "elab usp", "eLaber", "identidade do eLab", "marca do eLab", "no padrão do eLab", "brand eLab".
---

# eLab USP: marca para agentes

Este pacote transforma o Brand Book do eLab (v1.0, dez/2026) em regras e arquivos prontos. Comece pelas regras abaixo, depois leia **só** as referências que a tarefa pede (tabela "Onde está cada coisa") e copie tokens e logo de `assets/`, nunca de memória.

## Regras que nunca podem ser quebradas

1. **Fundo padrão é Tinta `#141313`**, nunca `#000000`. A interface é dark-first.
2. **Só existem 4 cores de marca:** Tinta `#141313`, Volt `#C6FF34`, Violeta `#8C52FF` e Papel `#F1F1F1`. As cores de interface e semânticas permitidas estão em `references/cores-tipografia.md`. Não invente tons nem gradientes.
3. **Nunca use `#B8FF00`, `#6A1FAC`, laranja ou amarelo.** São cores legadas ou erradas. <!-- brand-check: ignore -->
4. **Texto corrido só em Papel, Volt ou Tinta.** Violeta é só para títulos de 24 px ou mais em bold. Texto pequeno sobre fundo violeta usa Violeta-UI `#7A3FF0`.
5. **Fontes:** títulos em `Archivo` (substituta web da Heading Now), manchetes de impacto em `Bebas Neue` (sempre CAIXA-ALTA, via CSS) e texto em `Montserrat`. Nenhuma outra.
6. **Grafia:** `eLab` (e minúsculo, L maiúsculo). `ELAB` só dentro de manchete inteira em caixa-alta. Membros são `eLabers`; o perfil formado é `Builder`, com B maiúsculo; é `hackathon`.
7. **Em cada manchete, destaque uma palavra só**, em Volt (sobre Tinta/Violeta) ou Violeta (sobre Volt).
8. **Sem sombras, glow, glassmorphism ou gradientes decorativos.** Profundidade vem de contraste e formas chapadas.
9. **Fotos sempre em P&B.** A cor vem do layout.
10. **Logo: use os arquivos de `assets/logo/`.** Não redesenhe a lâmpada nem troque a fonte do wordmark.

## Onde está cada coisa

| Se a tarefa envolve… | Leia | Copie de `assets/` |
|---|---|---|
| Qualquer texto: copy, post, e-mail, edital, CTA, erro, 404 | `references/marca-e-voz.md` (seções 1–2) | — |
| Cores, contraste, fontes, escala tipográfica | `references/cores-tipografia.md` (seções 3–4) | `tokens/` |
| Logo, selo, favicon, estrela, blobs, starburst, retícula, ícones | `references/logo-grafismos.md` (seções 5 e 7) | `logo/` |
| Site, landing, dashboard, componente, formulário, SEO | `references/web.md` (seções 6, 8, 9, 10, 13, 14) | `tokens/`, `templates/landing.html` |
| Deck, slides, Google Slides, PowerPoint, Canva | `references/decks.md` (seção 15) | `templates/deck.html`, `logo/` |
| Página ou peça de um programa (Mete Marcha, Lidere…) | `references/sub-marcas.md` (seção 11) + a referência do formato | — |
| Entregar ou revisar qualquer peça | `references/checklist.md` (seção 16) | — |

As referências mantêm a numeração de seções do guia completo. Quando um texto disser "ver 8.1" ou "tabela 3.5", a tabela acima diz em qual arquivo está.

## Arquivos prontos

- `assets/logo/elab-selo-volt.svg`: selo padrão (círculo Volt, traço Tinta). Use sobre Tinta ou Violeta.
- `assets/logo/elab-selo-tinta.svg`: sobre fundo Volt. `elab-selo-papel.svg`: monocromático, sobre Papel.
- `assets/logo/elab-logo-tinta-sobre-papel.svg`, `elab-logo-papel-sobre-tinta.svg` e `elab-logo-tinta-sobre-volt.svg`: lockup completo (selo + "eLab / USP" em curvas) com fundo e área de proteção, para Canva, slides e impressão. PNGs de 3000 px em `assets/logo/png/`.
- `assets/logo/elab-simbolo.svg`: só a lâmpada, em `currentColor` (para herdar a cor do contexto).
- `assets/tokens/`: `elab-tokens.css`, `tailwind-v4.css`, `tailwind.config.js`, `elab-tokens.json` (W3C DTCG) e `fonts.html`. O `README.md` da pasta tem exemplos de classes Tailwind.
- `assets/templates/landing.html`: landing institucional completa (header, hero, KPIs, seção Volt, programas, CTA, footer).
- `assets/templates/deck.html`: deck HTML 1920×1080 com navegação por teclado, impressão em PDF e exemplos dos layouts L1, L2, L4, L12 e L15.

Para inline em HTML/React, o símbolo em `viewBox 0 0 690 690` e o componente `ElabMark` estão em `references/logo-grafismos.md` (5.2).

## Como trabalhar

1. **Identifique o formato** (web, deck, texto, peça social) e o público (seção 1: calouros, fundadores, parceiros, eLabers). Se for de um programa, leia `sub-marcas.md` para a cor de acento e a regra de endosso.
2. **Leia as referências da tabela** para esse formato. Não carregue as outras.
3. **Parta dos assets.** Em projeto novo, copie o arquivo de tokens do formato do projeto e o SVG do logo. Para página ou deck do zero, comece pelo template e troque o conteúdo.
4. **Escreva o texto na voz do eLab:** direto, provocativo, em "você", com verbos no imperativo e números como prova. Use a microcopy padrão da seção 2.3 exatamente como está.
5. **Verifique antes de entregar:**
   - Rode o verificador automático sobre os arquivos gerados:
     `python ../elab-revisao-marca/scripts/check_brand.py <arquivos ou pasta>`
     (no pacote avulso desta skill, o script fica em `scripts/check_brand.py`).
   - Percorra `references/checklist.md` para o formato. Para uma revisão completa, use a skill `elab-revisao-marca`.

## Decisões em aberto

- **Arquivo-mestre do designer:** a lâmpada foi reconstruída a partir do PNG do Canva (96% de sobreposição). Se aparecer o arquivo original, ele substitui a geometria dos SVGs.
- **Heading Now:** é a fonte oficial de display, mas não está no Google Fonts. Use Archivo na web; no Canva, use a Heading Now nativa.

<!-- brand-check: ignore-file (este arquivo documenta as regras e cita de propósito o que é proibido) -->
