# Cores e tipografia

> Parte do guia de marca do eLab USP (skill `elab-marca`). As seções mantêm a numeração do guia completo; o mapa de seções está no `SKILL.md`.

## 3. Design tokens

### 3.1 Cores de marca (core)
| Token | Hex | RGB | Papel | Proporção no conjunto |
|---|---|---|---|---|
| `--elab-ink` | `#141313` | 20 19 19 | Fundo dominante, texto sobre Volt | 50% |
| `--elab-volt` | `#C6FF34` | 198 255 52 | Cor-assinatura: CTA primário, destaques, selo do logo | 25% |
| `--elab-violet` | `#8C52FF` | 140 82 255 | Segunda voz: blocos de destaque, citações, títulos | 20% |
| `--elab-paper` | `#F1F1F1` | 241 241 241 | Texto principal sobre Tinta/Violeta, superfícies claras pontuais | 5% |

Referência para impresso: Volt CMYK 22 0 80 0 (Pantone ≈ 375/802) · Violeta CMYK 45 68 0 0 (Pantone ≈ 2665) · Tinta CMYK 0 5 5 92.

### 3.2 Cores de interface (derivadas e permitidas)
| Token | Valor | Uso |
|---|---|---|
| `--elab-ink-2` | `#1D1C1C` | Superfície elevada: cards, inputs, menus |
| `--elab-ink-3` | `#2A2929` | Superfície +2: hover de card, trilho de barras, divisores fortes |
| `--elab-ink-deep` | `#0F0E0E` | Seções alternadas de fundo (ritmo vertical) |
| `--elab-line` | `rgba(241,241,241,.12)` | Bordas e divisores sobre fundo escuro |
| `--elab-muted` | `#9A9898` | Texto secundário, legendas e placeholders (6,5:1 sobre Tinta) |
| `--elab-volt-hover` | `#D4FF66` | Hover de elementos Volt |
| `--elab-volt-press` | `#B3EB1F` | Active/pressed de elementos Volt |
| `--elab-violet-ui` | `#7A3FF0` | Violeta “de trabalho”: fundo de botões, chips e cards **com texto pequeno em Papel** (4,9:1). Visualmente lê como Violeta. |
| `--elab-violet-hover` | `#6C2FE6` | Hover de elementos Violeta/Violeta-UI (escurece = mais contraste) |
| `--elab-violet-press` | `#5F24D4` | Active/pressed de elementos Violeta |
| `--elab-halftone-shadow` | `#252736` | Só nos tons escuros de fotos em duotone/retícula |

### 3.3 Cores semânticas e de dados
Use **somente** para estados de sistema e gráficos com mais de 3 categorias. Nunca como cor decorativa.

| Token | Hex | Uso |
|---|---|---|
| `--elab-positive` | `#34D399` | Sucesso, indicador bom |
| `--elab-info` | `#38BDF8` | Informação, neutro |
| `--elab-warning` | `#F59E0B` | Atenção |
| `--elab-critical` | `#EC4899` | Erro, crítico (5,3:1 sobre Tinta) |

**Ordem de cores em gráficos:** `volt → violet → paper → info → warning → critical → positive`. Em gráfico de uma série, use Volt. Em comparação “nós vs. referência”, use Volt vs. `--elab-ink-3`.

### 3.4 Cores proibidas
`#000000` (use Tinta) · `#B8FF00` (verde legado) · `#6A1FAC` (roxo legado, 2,1:1 sobre Tinta) · `#E8E53A` (amarelo da era antiga) · `#F37021` (laranja do Mete Marcha antigo) · qualquer azul institucional · gradientes de marca.

### 3.5 Contraste (WCAG 2.2), pares aprovados
| Texto / elemento | Fundo | Razão | Liberado para |
|---|---|---|---|
| Volt | Tinta | 15,7:1 | Tudo (AAA) |
| Tinta | Volt | 15,7:1 | Tudo (AAA) |
| Papel | Tinta | 16,4:1 | Tudo (AAA) |
| Muted `#9A9898` | Tinta | 6,5:1 | Texto secundário (AA) |
| Tinta | Violeta | 4,2:1 | Só títulos e texto ≥ 18,66 px bold / 24 px regular |
| Papel | Violeta | 3,9:1 | Só títulos grandes |
| Papel | Violeta-UI `#7A3FF0` | 4,9:1 | Texto de botão, chips e parágrafos (AA) |
| Violeta | Tinta | 4,2:1 | Só títulos grandes e ícones ≥ 24 px |
| Violeta | Volt | 3,7:1 | Só títulos display (≥ 32 px) |
| `#6A1FAC` | Tinta | 2,1:1 | ❌ Proibido |

> Regra para texto pequeno (< 18,66 px bold / < 24 px regular) sobre violeta: o fundo passa a ser **Violeta-UI `#7A3FF0`** com texto Papel. O Violeta puro `#8C52FF` fica para áreas grandes, blobs, títulos e grafismos.

---

## 4. Tipografia

### 4.1 Famílias
| Papel | Fonte oficial | Fonte web (implemente com esta) | Pesos | Uso |
|---|---|---|---|---|
| Display | Heading Now 66 Bold | **Archivo** (variável, `wdth` 62–125) | 800, 900 | H1/H2, palavras-manifesto, números grandes |
| Impacto | Bebas Neue | **Bebas Neue** | 400 | Manchetes de hero, banners, títulos de seção curtos. **Sempre CAIXA-ALTA.** |
| Texto | Montserrat | **Montserrat** | 400, 500, 600, 700, 800 | Corpo, UI, labels, botões, tabelas, formulários |

Se o projeto tiver licença da Heading Now, coloque-a antes de Archivo no stack. Não use DM Sans, Inter, Roboto, Poppins ou fontes de sistema como fonte primária.

### 4.2 Carregamento
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&family=Bebas+Neue&family=Montserrat:ital,wght@0,400..800;1,400&display=swap" rel="stylesheet">
```
Next.js: use `next/font/google` com `Archivo({ subsets:['latin'], axes:['wdth'], variable:'--font-display' })`, `Bebas_Neue({ weight:'400', subsets:['latin'], variable:'--font-caps' })` e `Montserrat({ subsets:['latin'], variable:'--font-text' })`.

### 4.3 Stacks
```css
--font-display: "Heading Now", "Archivo", system-ui, sans-serif;
--font-caps: "Bebas Neue", "Archivo Narrow", Impact, sans-serif;
--font-text: "Montserrat", system-ui, -apple-system, "Segoe UI", sans-serif;
```

### 4.4 Escala (base 16 px, razão ~1,333, fluida)
| Token | Fonte | Tamanho | Peso | Line-height | Tracking | Extra |
|---|---|---|---|---|---|---|
| `display-xl` | display | `clamp(64px, 11vw, 180px)` | 900 | 0.9 | -0.02em | `font-stretch: 80%` |
| `display-l` | display | `clamp(48px, 7vw, 104px)` | 900 | 0.92 | -0.02em | `font-stretch: 80%` |
| `caps-xl` | caps | `clamp(56px, 8vw, 120px)` | 400 | 0.88 | 0.01em | uppercase |
| `caps-l` | caps | `clamp(40px, 5vw, 64px)` | 400 | 0.9 | 0.01em | uppercase |
| `h2` | display | `clamp(32px, 3.6vw, 52px)` | 800 | 1.02 | -0.015em | `font-stretch: 85%` |
| `h3` | display | `26px` | 800 | 1.05 | -0.01em | `font-stretch: 85%` |
| `h4` | text | `20px` | 800 | 1.25 | 0 | |
| `eyebrow` | text | `14–18px` | 500 | 1.3 | 0 | Precedido da estrela de 4 pontas. Cor Volt (Violeta sobre Volt). |
| `overline` | text | `12–13px` | 700 | 1.3 | 0.08em | uppercase, cor muted |
| `lead` | text | `clamp(18px, 1.6vw, 22px)` | 400 | 1.5 | 0 | `max-width: 62ch` |
| `body` | text | `16px` | 400 | 1.6 | 0 | `max-width: 70ch` |
| `body-sm` | text | `14px` | 400 | 1.55 | 0 | |
| `caption` | text | `13px` | 400 | 1.45 | 0 | cor muted |
| `button` | text | `15px` | 700 | 1 | 0.01em | sentence case (não uppercase) |

Mínimos: **14 px** em tela e **9 pt** em impresso. Destaque dentro de parágrafo: `font-weight: 800` (não use itálico para ênfase).

### 4.5 Regras de manchete
- Bebas Neue: **no máximo 6 palavras por linha** e no máximo 3 linhas no hero.
- Destaque **1 palavra** com `color: var(--elab-volt)` (sobre Tinta/Violeta) ou `var(--elab-violet)` (sobre Volt). A palavra destacada pode ser até 1,5× maior.
- Títulos em display (Archivo) usam caixa alta e baixa. Não aplique `uppercase` em Archivo.
- Número grande de KPI: display 900, `font-stretch: 75%`, line-height 0.85.

<!-- brand-check: ignore-file (este arquivo documenta as regras e cita de propósito o que é proibido) -->
