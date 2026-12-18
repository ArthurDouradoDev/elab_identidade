# Tokens do eLab USP

Copie o arquivo do formato que o projeto usa. Não transcreva os valores à mão.

| Arquivo | Para quê |
|---|---|
| `elab-tokens.css` | CSS puro: custom properties em `:root` e o fundo dark-first em `html` |
| `tailwind-v4.css` | Tailwind CSS v4 (`@theme`) |
| `tailwind.config.js` | Tailwind v3 (`theme.extend`) |
| `elab-tokens.json` | Design tokens no formato W3C DTCG (Figma Tokens, Style Dictionary) |
| `fonts.html` | `<link>` das fontes Archivo, Bebas Neue e Montserrat (Google Fonts) |

Next.js: em vez de `fonts.html`, use `next/font/google` com
`Archivo({ subsets:['latin'], axes:['wdth'], variable:'--font-display' })`,
`Bebas_Neue({ weight:'400', subsets:['latin'], variable:'--font-caps' })` e
`Montserrat({ subsets:['latin'], variable:'--font-text' })`.

Exemplos em Tailwind:
- Botão primário: `h-12 px-6 rounded-full bg-volt text-ink font-bold hover:bg-volt-hover active:bg-volt-press`
- Card: `rounded-lg bg-ink-2 border border-line p-7`
- Manchete: `font-caps uppercase text-[clamp(56px,8vw,120px)] leading-[.88]`
