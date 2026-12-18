# Instalação das skills de marca do eLab USP

> **Para o agente que está lendo isto:** a pessoa colou um prompt pedindo para instalar estas skills. Siga **só a seção que corresponde a você**. Antes de rodar qualquer comando, mostre à pessoa o que vai rodar. Os comandos daqui só clonam este repositório e copiam pastas; nada é executado do repositório durante a instalação. Ao terminar, faça a **verificação** do fim desta página.

Repositório: `https://github.com/ArthurDouradoDev/elab_identidade`

O pacote tem duas skills, cada uma é uma pasta com um `SKILL.md`:

| Skill | Pasta | Para quê |
|---|---|---|
| `elab-marca` | `skills/elab-marca/` | Criar qualquer peça com a marca do eLab |
| `elab-revisao-marca` | `skills/elab-revisao-marca/` | Revisar se uma peça está na marca |

As duas dependem uma da outra por caminho relativo (`../elab-marca/references/` e `../elab-revisao-marca/scripts/`). Por isso, **instale sempre as duas, lado a lado, na mesma pasta de skills.**

---

## 1. Claude Code

Instale como plugin, para receber as atualizações:

```bash
claude plugin marketplace add ArthurDouradoDev/elab_identidade
claude plugin install elab-identidade@elab-usp
```

- Conferir: `claude plugin list` deve mostrar `elab-identidade`.
- Atualizar: `claude plugin marketplace update elab-usp` e depois `claude plugin update elab-identidade@elab-usp`.
- A pessoa precisa **reiniciar a sessão** do Claude Code para as skills aparecerem.

Se o comando `claude` não estiver no PATH, peça à pessoa para digitar na sessão: `/plugin marketplace add ArthurDouradoDev/elab_identidade` e depois `/plugin install elab-identidade@elab-usp`.

## 2. Outros agentes com terminal e suporte a skills (Codex, Gemini CLI e similares)

Clone o repositório num lugar fixo e copie as duas pastas para a pasta de skills do agente.

| Agente | Pasta de skills do usuário |
|---|---|
| Codex CLI | `~/.codex/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| Outro | a pasta de skills que a documentação do agente indicar |

macOS / Linux / Git Bash:

```bash
git clone https://github.com/ArthurDouradoDev/elab_identidade ~/.elab-identidade
mkdir -p <PASTA_DE_SKILLS>
cp -R ~/.elab-identidade/skills/elab-marca ~/.elab-identidade/skills/elab-revisao-marca <PASTA_DE_SKILLS>/
```

Windows (PowerShell):

```powershell
git clone https://github.com/ArthurDouradoDev/elab_identidade "$HOME\.elab-identidade"
New-Item -ItemType Directory -Force "<PASTA_DE_SKILLS>" | Out-Null
Copy-Item -Recurse -Force "$HOME\.elab-identidade\skills\elab-marca","$HOME\.elab-identidade\skills\elab-revisao-marca" "<PASTA_DE_SKILLS>\"
```

- Atualizar: `git -C ~/.elab-identidade pull` e repita a cópia.
- Se já existir uma pasta `elab-marca` ou `elab-revisao-marca` no destino, pergunte à pessoa antes de sobrescrever.

## 3. Agentes com terminal, mas sem suporte a skills (Cursor, Copilot, Windsurf…)

Clone o repositório como na seção 2 (sem copiar para pasta de skills). Depois, no projeto em que a pessoa está trabalhando, adicione ao arquivo de regras do agente (`AGENTS.md`, `.cursor/rules/elab.mdc`, `.github/copilot-instructions.md` ou equivalente) este bloco, trocando o caminho pelo caminho real do clone:

```markdown
## Marca do eLab USP
Para qualquer coisa que leve a marca do eLab USP ou de um programa dele (site, deck,
post, texto), siga `~/.elab-identidade/skills/elab-marca/SKILL.md` e leia as referências
que ele indicar. Para revisar uma peça, siga `~/.elab-identidade/skills/elab-revisao-marca/SKILL.md`.
```

Pergunte à pessoa em qual projeto aplicar antes de editar o arquivo de regras.

## 4. Sem terminal (claude.ai, app do Claude, ChatGPT e similares)

Você não consegue instalar nada de forma permanente. Faça duas coisas:

1. **Para usar agora, nesta conversa:** leia o arquivo abaixo e siga as regras dele até o fim da conversa. Quando ele mandar ler uma referência (`references/<arquivo>.md`), leia de `https://raw.githubusercontent.com/ArthurDouradoDev/elab_identidade/main/skills/elab-marca/references/<arquivo>.md`.
   `https://raw.githubusercontent.com/ArthurDouradoDev/elab_identidade/main/skills/elab-marca/SKILL.md`
2. **Para deixar fixo (claude.ai):** explique à pessoa que ela precisa baixar os dois zips abaixo e enviá-los em **Configurações > Capabilities > Skills**. Cada zip já vem com tudo o que a skill precisa.
   - `https://github.com/ArthurDouradoDev/elab_identidade/raw/main/dist/elab-marca.zip`
   - `https://github.com/ArthurDouradoDev/elab_identidade/raw/main/dist/elab-revisao-marca.zip`

---

## Verificação (todos os casos)

Ao terminar, responda à pessoa com:

1. Onde as skills ficaram (plugin, pasta ou "só nesta conversa").
2. Como atualizar no caso dela.
3. Um teste rápido, respondendo pelas regras da skill: **qual é o hex da cor Volt do eLab e qual fonte vai nas manchetes de impacto?** A resposta certa é `#C6FF34` e Bebas Neue, sempre em caixa-alta. Se você respondeu outra coisa, a skill não carregou: diga isso à pessoa.
4. Se a instalação pediu reinício da sessão, avise.
