# elab-identidade

Skills de marca do **eLab USP** para agentes de IA. Com elas, qualquer membro pode pedir ao Claude (ou a outro agente) uma landing page, um deck, um post ou um texto, e o resultado já sai com as cores, as fontes, o logo e a voz do eLab. Também dá para pedir uma revisão de algo que já existe.

| Skill | Para quê |
|---|---|
| `elab-marca` | Criar qualquer coisa com a marca: sites, dashboards, decks, posts, textos. Traz regras, tokens, logo e templates. |
| `elab-revisao-marca` | Conferir se uma peça está na marca e listar o que corrigir. Inclui um verificador automático. |

Guia visual para os membros: [`index.html`](index.html). Ative o GitHub Pages (Settings > Pages > branch `main`, pasta raiz) para publicá-lo em `https://arthurdouradodev.github.io/elab_identidade/`.

## Instalação

### Claude Code

```
/plugin marketplace add ArthurDouradoDev/elab_identidade
/plugin install elab-identidade@elab-usp
```

Para testar sem publicar, aponte para a pasta local: `/plugin marketplace add C:/caminho/para/elab-identidade`.

### claude.ai (app e web)

1. Gere os pacotes: `python scripts/empacotar.py` (cria `dist/elab-marca.zip` e `dist/elab-revisao-marca.zip`).
2. Em **Configurações > Capabilities > Skills**, envie cada zip.

Cada zip funciona sozinho: o empacotador copia para dentro dele os arquivos que a skill usa da outra.

### Outros agentes (Codex, Gemini CLI, Cursor…)

As skills seguem o formato aberto `SKILL.md` (pasta com `SKILL.md` + `references/` + `assets/`). Copie a pasta de `dist/` descompactada para a pasta de skills do agente. Se ele não suportar skills, aponte o `AGENTS.md` do projeto para `skills/elab-marca/SKILL.md`.

## Como usar

Basta mencionar o eLab no pedido. Exemplos:

- "Cria uma landing page para as inscrições do Mete Marcha 2027."
- "Monta um deck de 10 slides de onboarding para os novos eLabers."
- "Escreve o texto do post de abertura do processo seletivo."
- "Revisa esse componente e vê se está no padrão do eLab." (usa `elab-revisao-marca`)

O verificador também roda sozinho, sem agente:

```
python skills/elab-revisao-marca/scripts/check_brand.py caminho/do/projeto
```

## Estrutura

```
elab-identidade/
├── .claude-plugin/            plugin.json + marketplace.json (Claude Code)
├── brandbook/                 Brand Book v1.0 em HTML (para pessoas)
├── scripts/empacotar.py       gera os zips de dist/
└── skills/
    ├── elab-marca/
    │   ├── SKILL.md           regras inegociáveis + mapa de onde está cada coisa
    │   ├── references/        guia dividido por tema (voz, cores, logo, web, decks, sub-marcas, checklist)
    │   └── assets/
    │       ├── logo/          SVGs do selo e do símbolo + PNGs de origem do Canva
    │       ├── tokens/        CSS, Tailwind v3/v4, JSON (W3C DTCG), fontes
    │       └── templates/     landing.html e deck.html
    └── elab-revisao-marca/
        ├── SKILL.md           roteiro de revisão e formato do relatório
        └── scripts/check_brand.py
```

## Como atualizar a marca

1. Edite o arquivo certo em `skills/elab-marca/references/` (ou o asset). As referências são a fonte da verdade; o brand book em HTML é a versão para pessoas e precisa ser atualizado junto quando a regra mudar.
2. Se mudar uma cor ou fonte, atualize **todos** os arquivos de `assets/tokens/`, os templates e a paleta do `check_brand.py` (`PALETTE`, `FORBIDDEN`, `FONT_OK`).
3. Rode `python skills/elab-revisao-marca/scripts/check_brand.py skills/elab-marca/assets` (tem que dar 0 erros).
4. Suba a versão em `.claude-plugin/plugin.json` e registre no `CHANGELOG.md`.
5. Abra um PR. Mudanças de regra (cor, fonte, logo) precisam de aprovação da equipe de marca.

Arquivos que citam de propósito algo proibido (documentação das regras, diagnósticos) levam o comentário `brand-check: ignore-file`, ou `brand-check: ignore` na linha.

## Pendências

- **Selo oficial:** decidir entre Volt com traço Tinta (guia) e branco sobre círculo preto (peças atuais do Canva).
- **Wordmark:** vetorizar o "eLab / USP". Hoje ele é aproximado com Montserrat 800.
- **Logo em alta:** o vetor atual foi reconstruído a partir de um PNG de 320 px do Canva (96% de sobreposição). Se existir o arquivo original do designer, ele deve substituir os SVGs de `assets/logo/`.
- **Brand book:** o HTML ainda cita cores legadas na parte de diagnóstico. Isso é intencional, mas o verificador acusa essas linhas se for rodado sobre ele.
