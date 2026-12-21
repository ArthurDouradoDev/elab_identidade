# elab-identidade

Skills de marca do **eLab USP** para agentes de IA. Com elas, qualquer membro pode pedir ao Claude (ou a outro agente) uma landing page, um deck, um post ou um texto, e o resultado já sai com as cores, as fontes, o logo e a voz do eLab. Também dá para pedir uma revisão de algo que já existe.

| Skill | Para quê |
|---|---|
| `elab-marca` | Criar qualquer coisa com a marca: sites, dashboards, decks, posts, textos. Traz regras, tokens, logo e templates. |
| `elab-revisao-marca` | Conferir se uma peça está na marca e listar o que corrigir. Inclui um verificador automático. |

Guia visual para os membros: [arthurdouradodev.github.io/elab_identidade](https://arthurdouradodev.github.io/elab_identidade/) (fonte em [`index.html`](index.html)).

## Instalação

### Jeito mais fácil: cole um prompt no seu agente

```
Quero usar a identidade de marca do eLab USP no que eu fizer com você.
Instale as skills do repositório https://github.com/ArthurDouradoDev/elab_identidade
seguindo as instruções de https://raw.githubusercontent.com/ArthurDouradoDev/elab_identidade/main/INSTALL.md,
na seção que se aplica a você.

- Se você tem terminal: instale de forma permanente e me mostre os comandos antes de rodar.
- Se não tem (ex.: claude.ai): leia as regras da skill, siga-as nesta conversa
  e me explique como deixar a instalação fixa.

No final, me diga onde instalou, como atualizar e faça o teste de verificação do INSTALL.md.
```

O agente segue o [`INSTALL.md`](INSTALL.md), que tem os passos de cada caso: Claude Code (plugin), agentes com pasta de skills (Codex, Gemini CLI), agentes sem skills (Cursor, Copilot) e agentes sem terminal (claude.ai). Mudou alguma coisa na instalação? Atualize o `INSTALL.md`; o prompt continua o mesmo.

### Na mão

- **Claude Code:** `/plugin marketplace add ArthurDouradoDev/elab_identidade` e `/plugin install elab-identidade@elab-usp`. Para testar sem publicar, use o caminho da pasta local no lugar do repositório.
- **claude.ai:** baixe [`dist/elab-marca.zip`](dist/elab-marca.zip) e [`dist/elab-revisao-marca.zip`](dist/elab-revisao-marca.zip) e envie cada um em **Configurações > Capabilities > Skills**. Cada zip funciona sozinho.
- **Outros agentes:** veja o [`INSTALL.md`](INSTALL.md).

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
├── INSTALL.md                 instruções de instalação que o agente segue
├── index.html                 guia visual (GitHub Pages)
├── dist/                      zips prontos para o claude.ai
├── scripts/empacotar.py       gera os zips de dist/
├── scripts/gerar_logos.py     gera os lockups do logo (SVG em curvas + PNG)
└── skills/
    ├── elab-marca/
    │   ├── SKILL.md           regras inegociáveis + mapa de onde está cada coisa
    │   ├── references/        guia dividido por tema (voz, cores, logo, web, decks, sub-marcas, checklist)
    │   └── assets/
    │       ├── logo/          selo, símbolo e lockups (SVG + PNG 3000 px) + PNGs de origem do Canva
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
4. Regere os zips com `python scripts/empacotar.py` (eles ficam versionados em `dist/` para quem instala pelo claude.ai), suba a versão em `.claude-plugin/plugin.json` e registre no `CHANGELOG.md`.
5. Abra um PR. Mudanças de regra (cor, fonte, logo) precisam de aprovação da equipe de marca.

Logo: o selo oficial é o Volt com traço Tinta. Os lockups completos (`elab-logo-*.svg` e `png/`) saem de `python scripts/gerar_logos.py <Montserrat variável> --png 3000`; regere-os se mudar a geometria da lâmpada ou do wordmark.

Arquivos que citam de propósito algo proibido (documentação das regras, diagnósticos) levam o comentário `brand-check: ignore-file`, ou `brand-check: ignore` na linha.

## Pendências

- **Arquivo-mestre do designer (opcional):** a lâmpada dos SVGs foi reconstruída a partir de um PNG de 320 px do Canva (96% de sobreposição). Se aparecer o original, troque a geometria em `assets/logo/` e rode `scripts/gerar_logos.py` de novo.
- **Brand book:** o HTML ainda cita cores legadas na parte de diagnóstico. Isso é intencional, mas o verificador acusa essas linhas se for rodado sobre ele.
