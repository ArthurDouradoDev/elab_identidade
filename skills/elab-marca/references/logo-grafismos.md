# Logo e elementos gráficos

> Parte do guia de marca do eLab USP (skill `elab-marca`). As seções mantêm a numeração do guia completo; o mapa de seções está no `SKILL.md`.

## 5. Logo

### 5.1 Anatomia
- **Símbolo:** lâmpada lapidada (polígono facetado + 3 linhas de base) dentro de um círculo.
- **Wordmark:** `eLab` em sans geométrica pesada (use Montserrat 800, letter-spacing -0.04em), com `USP` abaixo em Montserrat 400 a 27% do tamanho do wordmark.
- **Cor oficial do selo:** círculo **Volt** com traço **Tinta** (decidido em dez/2026; o branco sobre preto das peças antigas do Canva vira só a variação monocromática da tabela 5.3). O roxo `#6A1FAC` está aposentado.

### 5.2 SVG do símbolo (copie exatamente)
```html
<!-- Defina uma vez por página -->
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <defs>
    <symbol id="elab-bulb" viewBox="0 0 690 690">
      <g fill="none" stroke="currentColor" stroke-width="12" stroke-linejoin="round" stroke-linecap="round">
        <polygon points="216,127 347,80 478,126 524,265 414,496 276,496 166,265"/>
        <path d="M216 127 L524 265 M166 265 H524 M216 127 L276 496 M166 265 L414 496"/>
        <path d="M271 540 H416 M271 576 H416 M271 611 H416"/>
      </g>
    </symbol>
  </defs>
</svg>

<!-- Uso: selo padrão -->
<svg viewBox="0 0 690 690" width="40" height="40" role="img" aria-label="eLab USP">
  <circle cx="345" cy="345" r="330" fill="#C6FF34"/>
  <use href="#elab-bulb" width="690" height="690" color="#141313"/>
</svg>
```

Componente React autocontido:
```tsx
type Variant = "volt" | "ink" | "paper";
const MAP: Record<Variant, { bg: string; fg: string }> = {
  volt:  { bg: "#C6FF34", fg: "#141313" }, // padrão, sobre Tinta ou Violeta
  ink:   { bg: "#141313", fg: "#C6FF34" }, // sobre Volt
  paper: { bg: "#141313", fg: "#F1F1F1" }, // monocromático sobre Papel
};
export function ElabMark({ size = 40, variant = "volt", title = "eLab USP" }:
  { size?: number; variant?: Variant; title?: string }) {
  const { bg, fg } = MAP[variant];
  return (
    <svg viewBox="0 0 690 690" width={size} height={size} role="img" aria-label={title}>
      <circle cx="345" cy="345" r="330" fill={bg} />
      <g fill="none" stroke={fg} strokeWidth={12} strokeLinejoin="round" strokeLinecap="round">
        <polygon points="216,127 347,80 478,126 524,265 414,496 276,496 166,265" />
        <path d="M216 127 L524 265 M166 265 H524 M216 127 L276 496 M166 265 L414 496" />
        <path d="M271 540 H416 M271 576 H416 M271 611 H416" />
      </g>
    </svg>
  );
}
```

Lockup (símbolo + wordmark):
```html
<a class="elab-lockup" href="/" aria-label="eLab USP, início">
  <svg viewBox="0 0 690 690" aria-hidden="true"><circle cx="345" cy="345" r="330" fill="#C6FF34"/><use href="#elab-bulb" width="690" height="690" color="#141313"/></svg>
  <span class="elab-wm">eLab<em>USP</em></span>
</a>
```
```css
.elab-lockup{display:inline-flex;align-items:center;gap:.28em;font-size:32px;text-decoration:none;color:var(--elab-paper)}
.elab-lockup svg{width:1.05em;height:1.05em}
.elab-wm{font-family:var(--font-text);font-weight:800;letter-spacing:-.04em;line-height:.8;position:relative}
.elab-wm em{position:absolute;left:.06em;top:100%;margin-top:.2em;font-style:normal;font-weight:400;font-size:.27em;letter-spacing:.02em;color:var(--elab-volt)}
```
> Geometria medida sobre o PNG oficial do Canva (dez/2026, 96% de sobreposição). Arquivos prontos em `assets/logo/`: `elab-simbolo.svg` (traço em `currentColor`), `elab-selo-volt.svg`, `elab-selo-tinta.svg` e `elab-selo-papel.svg`. Use esses arquivos em vez de redesenhar.

**Lockups prontos (wordmark em curvas).** Para peças fora da web (Canva, slides, impressão, e-mail), use os arquivos abaixo em vez de digitar o wordmark. O texto está convertido em curvas (Montserrat 800/400), então não depende de fonte instalada. Cada arquivo já tem fundo e a área de proteção como margem.

| Arquivo | Versão | Quando usar |
|---|---|---|
| `elab-logo-tinta-sobre-papel.svg` | Preto com fundo branco (Papel) | Documentos, impressão, fundos claros |
| `elab-logo-papel-sobre-tinta.svg` | Branco com fundo preto (Tinta) | Monocromático sobre escuro, quando o Volt não cabe |
| `elab-logo-tinta-sobre-volt.svg` | Preto com fundo Volt | Capas, peças de impacto, avatar |

PNGs de 3000 px de largura dos mesmos arquivos ficam em `assets/logo/png/`. Para regerar (outro tamanho, ajuste de geometria), use `scripts/gerar_logos.py` na raiz do repositório.

### 5.3 Variações permitidas
| Fundo | Círculo | Traço | Wordmark | “USP” |
|---|---|---|---|---|
| Tinta (padrão) | Volt | Tinta | Papel | Volt |
| Volt | Tinta | Volt | Tinta | Tinta |
| Violeta | Volt | Tinta | Papel | Papel |
| Papel | Tinta | Papel | Tinta | Tinta |
| Tinta (monocromático) | Papel | Tinta | Papel | Papel |

### 5.4 Regras
- **Área de proteção:** metade do diâmetro do círculo em todos os lados.
- **Tamanho mínimo:** símbolo com 24 px (tela) / 8 mm (impresso); lockup com 120 px de largura / 30 mm. Abaixo disso, use só o símbolo.
- **Header:** lockup com altura de 28–36 px. **Favicon:** só o símbolo (variante volt), gerado em 32, 180 e 512 px.
- **Selo de canto** (em banners/cards de destaque): símbolo no canto inferior esquerdo, diâmetro = 7% da largura da peça e margem de 4%.
- **Proibido:** usar o roxo `#6A1FAC`; distorcer; rotacionar; aplicar sombra, glow ou contorno; colocar sobre foto sem área de proteção; recolorir fora da tabela 5.3; trocar a fonte do wordmark; animar o traço do símbolo de forma que ele fique ilegível.


---

## 7. Elementos gráficos

### 7.1 Estrela de 4 pontas (assinatura)
```html
<svg viewBox="0 0 100 100" width="20" height="20" aria-hidden="true">
  <path fill="currentColor" d="M50 0C54 34 66 46 100 50 66 54 54 66 50 100 46 66 34 54 0 50 34 46 46 34 50 0Z"/>
</svg>
```
- Prefixo de **eyebrow** (pergunta curta acima do título: “Por que existimos?”), marcador de valores e de lista curta de destaques.
- Cor: Volt sobre escuro e Violeta sobre Volt. Tamanho = 1,1× a altura da linha do eyebrow.
- Também pode ser marcador em timeline (estrelas grandes ligadas por linha de 4 px, como no slide “Valores”).

### 7.2 Blobs / círculos
- Círculos chapados (Volt ou Violeta) **vazando a borda** da seção ou do card, nunca inteiros no quadro.
- Tamanho de 40–65% da largura do container. `pointer-events:none`. O texto fica sempre acima (`z-index`) e **nunca sobre a área do blob** se o contraste cair abaixo do par aprovado.
```css
.blob{position:absolute;border-radius:50%;pointer-events:none}
.blob--violet{background:var(--elab-violet);width:62vw;aspect-ratio:1;right:-18vw;top:-20vw}
```

### 7.3 Explosão (starburst)
Para uma chamada de impacto por página (ex.: “Se parece loucura…”):
```html
<svg viewBox="0 0 200 200" aria-hidden="true"><polygon fill="currentColor" points="100,0 118,62 182,38 140,90 200,118 134,124 150,190 100,142 48,196 64,128 0,112 60,88 20,30 84,58"/></svg>
```

### 7.4 Cortes diagonais / triangulares
Rasgos chapados entre Volt e Tinta (ou Violeta e Tinta), entrando pela borda direita. Use `clip-path` ou SVG `preserveAspectRatio="none"`. No máximo 3 triângulos por bloco.

### 7.5 Aspas gigantes
Aspas `“ ”` em display 900, cor Violeta, com 200–300 px de altura, ancoradas nos cantos de blocos de citação.

### 7.6 Retícula (halftone)
Textura-assinatura para fotos de pessoas e fundos:
```css
.halftone{
  background-color:var(--elab-volt);
  background-image:radial-gradient(circle at center,var(--elab-ink) 0 38%,transparent 40%);
  background-size:9px 9px;
  -webkit-mask-image:radial-gradient(ellipse 70% 80% at 50% 45%,#000 30%,transparent 72%);
          mask-image:radial-gradient(ellipse 70% 80% at 50% 45%,#000 30%,transparent 72%);
}
```

### 7.7 Ícones
- Biblioteca: **Lucide** (ou Phosphor “bold”). Traço de 2 px, cantos arredondados, `currentColor`.
- Tamanhos: 16 / 20 / 24 px. Sem ícones coloridos multitom, sem emoji como ícone.

<!-- brand-check: ignore-file (este arquivo documenta as regras e cita de propósito o que é proibido) -->
