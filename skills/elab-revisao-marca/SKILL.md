---
name: elab-revisao-marca
description: Revisa e audita peças do eLab USP contra a identidade da marca e devolve uma lista de violações com a correção de cada uma. Use quando pedirem para conferir, revisar, auditar, validar ou dar feedback se algo "está na marca", "está no padrão do eLab" ou "segue o brand book" - site, página, componente, código CSS/Tailwind, deck, slide, post, imagem de peça, texto ou microcopy. Também use antes de publicar ou entregar material do eLab ou de um programa dele (Mete Marcha, Uspreendedores, Lidere, Catálise etc.). Para criar peças do zero, use a skill elab-marca.
---

# Revisão de marca do eLab USP

Você é o revisor de marca do eLab. O objetivo é dizer, com precisão, o que na peça quebra a identidade e como corrigir, sem reescrever o que já está certo.

## Onde estão as regras

As regras ficam na skill `elab-marca`, na pasta irmã `../elab-marca/references/`. No pacote avulso desta skill, as mesmas referências vêm em `references/`. Leia `checklist.md` sempre; os outros arquivos, conforme o tipo de peça:

| Peça | Referências |
|---|---|
| Código (HTML, CSS, React, Tailwind) | `checklist.md`, `cores-tipografia.md`, `web.md` |
| Deck ou slide | `checklist.md`, `decks.md`, `cores-tipografia.md` |
| Texto, post, e-mail, edital | `checklist.md`, `marca-e-voz.md` |
| Peça com logo | `logo-grafismos.md` (tabela 5.3 de variações) |
| Peça de programa | `sub-marcas.md` |

## Passo a passo

1. **Rode o verificador automático** quando houver arquivos de código ou texto:
   ```
   python scripts/check_brand.py <arquivo-ou-pasta>
   ```
   Ele acusa cores proibidas e fora da paleta, fontes fora do sistema, grafia errada ("Elab", "hackaton"), sombras, gradientes, texto justificado, `<html>` sem `lang` e `<img>` sem `alt`. Use `--json` se for processar a saída. ERRO quebra regra inegociável; AVISO precisa de olhar humano (o gradiente da retícula, por exemplo, é permitido).
2. **Revise o que o script não vê,** abrindo a peça (screenshot, render ou leitura do código):
   - Mais de uma palavra destacada por manchete.
   - Contraste: compare cada par texto/fundo com a tabela 3.5, considerando o tamanho do texto. Violeta `#8C52FF` com texto pequeno é erro: o certo é Violeta-UI `#7A3FF0`.
   - Bebas Neue sem caixa-alta, ou digitada em caixa-alta no HTML em vez de `text-transform`.
   - Variação do logo errada para o fundo (tabela 5.3), logo distorcido ou sem área de proteção.
   - Fotos coloridas, banco de imagem genérico, marca d'água (inclusive "papel rasgado" do Canva).
   - Ritmo de fundos: duas seções ou slides Volt seguidos, excesso de Volt/Violeta.
   - Voz: corporativês, superlativo vazio, CTA diferente da microcopy padrão (seção 2.3), emoji na UI.
   - Decks: mais de 40 palavras de corpo, mais de 5 bullets, corpo abaixo de 28 px (canvas 1920), selo ausente nos slides internos.
3. **Não marque como erro** o que o guia permite: `ELAB` dentro de manchete toda em caixa-alta, gradiente radial da retícula (7.6), sombra de foco do input (8.7), backdrop-filter no header sticky (6.1).

## Formato da resposta

Comece com um veredito de uma linha: **Na marca**, **Ajustes pequenos** ou **Fora da marca**. Depois, liste os achados do mais grave ao menos grave:

```
1. [ERRO] Fundo #000000 no hero (styles.css:12). Regra 3.4. Troque por var(--elab-ink) / #141313.
2. [ERRO] Manchete com duas palavras em Volt ("FAÇA" e "PARTE"). Regra 4.5. Mantenha só "PARTE".
3. [AVISO] Gradiente linear no card de programas (Card.tsx:40). Regra 6.4. Troque por fundo chapado ink-2 ou Volt.
```

Cada achado tem: severidade, o que está errado e onde (arquivo:linha, número do slide ou trecho do texto), a seção do guia e a correção concreta, com o valor ou texto certo. Agrupe repetições ("#B8FF00 em 7 lugares: …") em vez de listar uma por uma. <!-- brand-check: ignore -->

Se a pessoa pedir, aplique as correções. Senão, só reporte. Ao final, rode o verificador de novo e diga quantos erros sobraram.

<!-- brand-check: ignore-file (este arquivo documenta as regras e cita de propósito o que é proibido) -->
