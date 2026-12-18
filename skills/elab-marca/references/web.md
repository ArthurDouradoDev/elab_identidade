# Sites e plataformas: layout, componentes, movimento, acessibilidade e templates

> Parte do guia de marca do eLab USP (skill `elab-marca`). As seções mantêm a numeração do guia completo; o mapa de seções está no `SKILL.md`.

## 6. Layout, espaçamento e forma

### 6.1 Grid e breakpoints
| Token | Valor |
|---|---|
| Container máx. | `1240px` |
| Padding lateral | `32px` (desktop) · `20px` (≤ 620px) |
| Colunas | 12 colunas, gutter `20px` |
| Breakpoints | `sm 620px` · `md 900px` · `lg 1240px` · `xl 1440px` |
| Navegação sticky | altura `62px`, fundo `rgba(20,19,19,.86)` + `backdrop-filter: blur(12px)`, borda inferior `--elab-line` |

### 6.2 Espaçamento (base 4)
`4 · 8 · 12 · 16 · 20 · 24 · 28 · 32 · 40 · 48 · 56 · 80 · 120`
- Padding vertical de seção: **120px** desktop / **84px** mobile.
- Espaço entre título de seção e conteúdo: **56px**.
- Gap de grid de cards: **20px**.
- Padding interno de card: **28px** (compacto: 20px).

### 6.3 Raios
| Token | Valor | Uso |
|---|---|---|
| `--radius-sm` | `12px` | Inputs, chips pequenos, thumbnails |
| `--radius-md` | `20px` | Cards compactos, tiles |
| `--radius-lg` | `28px` | Cards principais, blocos de destaque, stat cards |
| `--radius-pill` | `999px` | Botões, tags, badges, pills de navegação |

Os cantos são sempre arredondados e generosos. Nunca use raio 0, exceto em fotos full-bleed e em cortes diagonais.

### 6.4 Elevação
- **Não use `box-shadow`** decorativa. A hierarquia vem de superfícies: `ink → ink-2 → ink-3`.
- Borda de card: `1px solid var(--elab-line)`.
- Card em destaque: troque o fundo inteiro para Volt ou Violeta, em vez de “levantar” com sombra.
- Exceção: a sombra de foco é permitida (ver 8.1).

### 6.5 Ritmo de seções
Alterne o fundo das seções para criar ritmo: `ink → ink-deep → volt → ink → violet → ink-deep…`. Não coloque duas seções Volt ou Violeta seguidas. No máximo **1 seção Volt e 1 seção Violeta a cada 4 seções**.


---

## 8. Componentes

> Todos os componentes são dark-first. Os estados usam os tokens da seção 3. Transições: `150ms cubic-bezier(.2,.8,.2,1)`.

### 8.1 Foco (obrigatório em todo elemento interativo)
```css
:focus-visible{outline:2px solid var(--elab-volt);outline-offset:3px;border-radius:inherit}
.on-volt :focus-visible{outline-color:var(--elab-ink)}
```

### 8.2 Botões
| Variante | Fundo | Texto | Borda | Hover | Active | Uso |
|---|---|---|---|---|---|---|
| `primary` | Volt | Tinta | — | `--elab-volt-hover` | `--elab-volt-press` | 1 por tela/seção. Ação principal. |
| `secondary` | transparente | Papel | `1.5px solid var(--elab-paper)` | fundo Papel, texto Tinta | — | Ação alternativa |
| `violet` | Violeta-UI `#7A3FF0` | Papel (700) | — | `--elab-violet-hover` | `--elab-violet-press` | Destaque sobre fundo Volt ou Tinta |
| `ghost` | transparente | Volt | — | fundo `--elab-ink-3` | — | Ações terciárias, links de navegação |
| `on-volt` | Tinta | Volt | — | fundo `#2A2929` | — | Botão primário dentro de seção Volt |

Specs comuns:
```css
.btn{display:inline-flex;align-items:center;gap:8px;height:48px;padding:0 24px;border-radius:999px;
     font:700 15px/1 var(--font-text);letter-spacing:.01em;border:0;cursor:pointer;transition:background .15s,color .15s,transform .15s}
.btn:active{transform:translateY(1px)}
.btn--sm{height:36px;padding:0 16px;font-size:14px}
.btn--lg{height:56px;padding:0 32px;font-size:16px}
.btn[disabled]{opacity:.4;cursor:not-allowed}
```
- Ícone à direita para ação de avanço (`→`), à esquerda para ação de contexto.
- Texto em sentence case e no imperativo (“Quero participar”), nunca em CAIXA-ALTA.

### 8.3 Links
- Em texto corrido: cor Volt, `text-decoration: underline`, `text-underline-offset: 3px`, `text-decoration-thickness: 1.5px`. No hover, a cor vira Papel.
- Sobre Volt: cor Tinta, sublinhado.

### 8.4 Cards
| Variante | Fundo | Borda | Raio | Padding |
|---|---|---|---|---|
| `default` | `--elab-ink-2` | `--elab-line` | 28px | 28px |
| `interactive` | `--elab-ink-2` → hover `--elab-ink-3` | `--elab-line` → hover Volt | 28px | 28px |
| `highlight-volt` | Volt | — | 28px | 28px · texto Tinta |
| `highlight-violet` | Violeta (só título/número) ou Violeta-UI (se tiver corpo de texto) | — | 28px | 28px · títulos Papel/Volt, corpo Papel 16px |

Título do card: display 800, 26 px, `font-stretch:85%`. Overline (opcional): 13 px, 700, uppercase, `letter-spacing:.08em`, muted.

### 8.5 Stat / KPI card
```html
<div class="stat"><div class="stat__n">+17</div><div class="stat__l">startups desenvolvidas</div></div>
```
```css
.stat{border-radius:28px;padding:26px;background:var(--elab-volt);color:var(--elab-ink)}
.stat__n{font:900 clamp(56px,6vw,84px)/.85 var(--font-display);font-stretch:75%}
.stat__l{margin-top:8px;font:700 13px/1.3 var(--font-text);text-transform:uppercase;letter-spacing:.04em}
```
Variações: Volt, Violeta (texto Papel) ou `ink-2` com borda (texto Papel). Em grupos de 4, alterne: Volt → Violeta → Ink → Volt.

### 8.6 Badges / tags / pills
- Altura 24–28 px, padding `4px 12px`, raio pill, `12px/700`, `letter-spacing:.04em`.
- Variantes: Volt (texto Tinta) · Violeta (texto Papel) · Ink (fundo `ink-2`, borda line, texto Papel) · semânticas (positive, warning e critical, todas com texto Tinta: o branco sobre `#EC4899` dá só 3,5:1).

### 8.7 Formulários
```css
.field{display:grid;gap:8px}
.label{font:600 14px/1.3 var(--font-text);color:var(--elab-paper)}
.input{height:52px;padding:0 16px;border-radius:12px;background:var(--elab-ink-2);
       border:1.5px solid var(--elab-line);color:var(--elab-paper);font:400 16px/1.4 var(--font-text)}
.input::placeholder{color:var(--elab-muted)}
.input:hover{border-color:rgba(241,241,241,.28)}
.input:focus{outline:none;border-color:var(--elab-volt);box-shadow:0 0 0 3px rgba(198,255,52,.25)}
.input[aria-invalid="true"]{border-color:var(--elab-critical)}
.help{font:400 13px/1.4 var(--font-text);color:var(--elab-muted)}
.error{font:600 13px/1.4 var(--font-text);color:var(--elab-critical)}
```
- Label sempre visível acima do campo, nunca só placeholder.
- Textarea: `min-height:140px`, `padding:14px 16px`.
- Checkbox/radio: 20 px, marcado = fundo Volt com check Tinta.
- Select: mesmo estilo do input, com chevron Lucide de 20 px na cor muted.
- Fonte do input sempre ≥ 16 px (evita zoom no iOS).

### 8.8 Navegação
- **Header:** sticky com 62 px, lockup à esquerda, links em pills (`13px/600`, padding `7px 12px`, hover `ink-3` + texto Volt) e CTA primário `btn--sm` à direita.
- **Mobile (< 900px):** menu hambúrguer abrindo um painel fullscreen Tinta, com links em Bebas Neue de 48 px empilhados e o CTA Volt no rodapé do painel.
- **Link ativo:** texto Volt + ponto Volt de 6 px abaixo, ou pill `ink-3`.
- **Footer:** fundo `ink-deep`, borda superior line, lockup, assinatura “O laboratório de ideias da USP”, links em 14 px muted e ícone do Instagram `@elab_usp`.

### 8.9 Hero (padrão de página)
Estrutura:
1. Símbolo do logo (90–150 px), opcional.
2. Eyebrow com estrela: pergunta ou contexto.
3. Manchete: display-xl (Archivo) ou caps-xl (Bebas), 2–3 linhas, 1 palavra em Volt.
4. Lead (≤ 2 frases) em `lead`.
5. CTA primário + CTA secundário.
6. Blobs: 1 Violeta grande vazando no canto superior direito e, opcionalmente, 1 Volt menor no canto inferior direito, **nunca atrás do texto**.

`min-height: calc(100vh - 62px)`, `overflow:hidden` na seção.

### 8.10 Seções de conteúdo
Cabeçalho de seção padrão:
```html
<div class="sec-head">
  <div class="sec-num">01</div>       <!-- Bebas 90–170px, texto vazado com -webkit-text-stroke: 2px Violeta -->
  <div>
    <span class="eyebrow"><svg>★</svg>Como a marca está hoje?</span>
    <h2 class="display-l">Diagnóstico</h2>
  </div>
</div>
```
Numeração vazada: em fundo Tinta, stroke Violeta; em Volt, stroke Tinta; em Violeta, stroke Volt.

### 8.11 Citação / depoimento
Fundo Violeta ou `ink-2`, aspas gigantes Violeta (ou Tinta sobre Violeta), texto em Bebas `caps-l` com 1 palavra em Volt e atribuição em `body-sm` 600.

### 8.12 Tabelas
- Cabeçalho: `12px/700`, uppercase, `letter-spacing:.08em`, muted.
- Linhas: `14–15px`, padding `12px`, divisor `1px var(--elab-line)`. Sem zebra e sem bordas verticais.
- Números alinhados à direita, com `font-variant-numeric: tabular-nums`.

### 8.13 Modais, toasts e tooltips
- **Modal:** fundo `ink-2`, raio 28px, padding 32px, overlay `rgba(15,14,14,.8)`, largura máx. 560px, título display 800 com 28px e botão de fechar `ghost` 40px.
- **Toast:** pill Volt com texto Tinta 700 e 14px, entrando de baixo, por 1,4–4 s. O de erro usa fundo critical e texto Tinta.
- **Tooltip:** fundo Papel, texto Tinta 13px/500, raio 8px e padding `6px 10px`.

### 8.14 Gráficos e dados
- Barras horizontais com trilho `ink-3`, altura 8–10 px e raio pill.
- Valor ao lado em Bebas Neue (24–40 px) na mesma cor da barra.
- Cor: Volt para o principal e Violeta para o secundário. As semânticas (seção 3.3) entram só quando o dado for bom/atenção/crítico.
- Grid lines `rgba(241,241,241,.08)` e labels de eixo 12 px muted. Sem fundo, sem 3D e sem pizza com mais de 3 fatias.
- Sempre com fonte/legenda em `caption`: “Fonte: … · n = …”.

### 8.15 Imagens e fotografia
- **Sempre P&B:** `filter: grayscale(1) contrast(1.1)`.
- Pessoas recortadas (PNG sem fundo) + retícula de 4–6 px sobre um blob Volt ou Violeta, com sombras puxadas para `#252736`.
- Fotos de grupo/evento: P&B + duotone violeta leve (`mix-blend-mode: multiply` com camada Violeta a 30%).
- Mosaico de contexto: grade irregular de fotos P&B sobre Tinta, gap 16–24 px, sem raio.
- Raio das imagens dentro de cards: 20–28 px.
- `alt` obrigatório e descritivo. Lazy-load abaixo da dobra.
- **Proibido:** fotos coloridas saturadas, céu estrelado/astronauta como estética, imagens com marca d’água (inclusive Canva) e rostos de figuras públicas sem contexto editorial.

---

## 9. Movimento

| Token | Valor | Uso |
|---|---|---|
| `--ease-out` | `cubic-bezier(.2,.8,.2,1)` | Padrão |
| `--dur-fast` | `150ms` | Hover, foco, toggles |
| `--dur-base` | `250ms` | Toasts, dropdowns, accordions |
| `--dur-slow` | `500ms` | Entrada de seções e blobs |

- Entrada de seção: `opacity 0 → 1` + `translateY(24px → 0)`, só na primeira vez que a seção entra na viewport.
- Os blobs podem ter parallax leve (≤ 40 px de deslocamento) ou rotação lenta da estrela/starburst (≥ 20 s por volta).
- Manchetes podem revelar palavra a palavra em até 600 ms no total.
- **Respeite `prefers-reduced-motion: reduce`:** desligue parallax, rotação e reveal.
- Proibido: bounce, elastic, shake (exceto 1 shake curto em erro de formulário), autoplay de carrossel < 5 s.

---

## 10. Acessibilidade (checklist obrigatório)

- [ ] Todos os pares texto/fundo estão na tabela 3.5 com a liberação correta para o tamanho usado.
- [ ] `:focus-visible` visível em todos os interativos (8.1).
- [ ] Alvos de toque ≥ 44×44 px.
- [ ] `lang="pt-BR"` no `<html>`.
- [ ] Hierarquia de headings sem pular níveis; um único `<h1>` por página.
- [ ] Bebas Neue em caixa-alta é feita via CSS (`text-transform`), não digitada em caixa-alta no HTML (para leitores de tela).
- [ ] Logo com `role="img"` + `aria-label="eLab USP"`; grafismos decorativos com `aria-hidden="true"`.
- [ ] Nenhuma informação transmitida só por cor (use rótulo ou ícone junto da cor semântica).
- [ ] `prefers-reduced-motion` respeitado.
- [ ] Formulários com `<label>` associado, erros via `aria-describedby` e `aria-invalid`.


---

## 13. Metadados, SEO e assets de página

```html
<html lang="pt-BR">
<meta name="theme-color" content="#141313">
<meta name="color-scheme" content="dark">
<title>{Página} · eLab USP</title>
<meta name="description" content="eLab USP: o laboratório de ideias da USP. Formamos Builders que tiram ideias do papel por meio de eventos, cursos, hackathons e mentorias.">
<meta property="og:site_name" content="eLab USP">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">   <!-- símbolo variante volt -->
<link rel="apple-touch-icon" href="/apple-touch-icon.png">  <!-- 180px, fundo Tinta, símbolo centralizado a 70% -->
```
- **Padrão de título:** `{Página} · eLab USP`. Na home: `eLab USP · O laboratório de ideias da USP`.
- **Imagem OG (1200×630):** fundo Tinta, blob Violeta vazando à direita, manchete em Bebas Neue com 1 palavra Volt, selo no canto inferior esquerdo e nenhuma foto colorida.
- **Web manifest:** `background_color` e `theme_color` = `#141313`.

---

## 14. Templates de página (estrutura recomendada)

**Landing institucional**
1. Hero (8.9): “O eLab não é o que você **imagina**”
2. Quem somos: lead + 4 stat cards (+10 anos · +17 startups · +30 cursos · 5 eventos)
3. Seção Volt: propósito e missão em `h2` display
4. Pilares: 3 cards Tinta (Inspirar / Capacitar / Conectar) com título em Bebas Volt
5. Programas: grid de cards `interactive` (seção 11)
6. Valores: timeline com estrelas Violeta
7. Citação/depoimento em bloco Violeta
8. CTA final: fundo Volt, manchete Tinta, botão `on-volt`
9. Footer

**Página de programa** (ex.: Mete Marcha): hero com nome em Bebas + linha “Um programa do eLab USP” → o que é → para quem → trilha/etapas (timeline com estrelas) → datas (cards) → FAQ (accordion `ink-2`) → CTA de inscrição.

**Dashboard / plataforma logada:** sidebar `ink-deep` (240 px) com o símbolo no topo e itens 14 px/600 (ativo = pill `ink-3` + texto Volt); área principal Tinta; KPIs em stat cards; tabelas (8.12); gráficos (8.14). Em telas densas, troque display-xl por `h2` e use Bebas só nos KPIs.

<!-- brand-check: ignore-file (este arquivo documenta as regras e cita de propósito o que é proibido) -->
