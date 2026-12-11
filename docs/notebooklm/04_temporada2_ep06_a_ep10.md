# 04 — Temporada 2 (EP06–EP10): Novo Padrão de Encerramento Dramático

## Showcase Consolidado (`season2_ep06_to_ep10.md`)

# Temporada 2 (EP06–EP10) — Canal de Curiosidades & Variedades

Todos os **5 episódios da Temporada 2** (`9:16`, `720×1280`, **Look A — 10fps Editorial Archival CRT**, áudio em Português PT-BR mixado com foley sintético) foram produzidos, estilizados com scanlines/granulação de arquivo e aprovados nos **3 portões obrigatórios de QA visual (`Gate 1`, `Gate 2`, `Gate 3` → `VERDICT: PASS`)**.

> [!IMPORTANT]
> **Upgrade de Encerramento (Temporada 2):**
> - **Zero cauda morta após a narração:** corte calibrado com `~1.0s–1.4s` de sustentação dramática após a última palavra falada (`edge-tts --rate="+6%"`).
> - **Clímax posicionando o espectador (`s09 → s10`):** virada em 2ª pessoa (`você`/`seu`) seguida por tese final contundente e mecânicas físicas exclusivas por episódio (`Placa Carmim Heavy Drop`, `Hand-Follow-Path Sublinhado Duplo`, `Dark Iris Squeeze`, `Walnut Stamp Slam` e `Manifesto Borda Dourada`).

---

## Tabela Técnica e Verificação de Movimento (`audit_motion.py`)

| Episódio | Tema | Mecânica Final (`s10`) | Duração | Quadros (`30fps`) | Cadência Efetiva | Trava `mod3` (Fase 2) | Scanline (`px` / `p2p`) | Cortes | Gates 1 / 2 / 3 | Master Local |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **EP06** | Motor a 6.000 RPM | Placa carmim Heavy Drop: `A CENTÍMETROS DOS SEUS PÉS` | `24.0s` | `720` | `10.01 fps` | `{0:0, 1:0, 2:240}` | `5.42 px` / `35.33%` | `12` | PASS / PASS / PASS | [out_master.mp4](file:///C:/Users/AutoMolasFort/.gemini/antigravity/scratch/canal-curiosidades-motion/ep06-motor/out_master.mp4) |
| **EP07** | Logos ocultos no cotidiano | Sublinhado duplo `Hand-Follow-Path`: `SEU CÉREBRO JÁ OBEDECEU` | `22.2s` | `666` | `10.02 fps` | `{0:0, 1:0, 2:222}` | `5.33 px` / `29.02%` | `9` | PASS / PASS / PASS | [out_master.mp4](file:///C:/Users/AutoMolasFort/.gemini/antigravity/scratch/canal-curiosidades-motion/ep07-marcas/out_master.mp4) |
| **EP08** | Paralisia noturna (Sono REM) | `Dark Iris Squeeze`: `PRESO DENTRO DE SI MESMO` | `21.0s` | `630` | `10.02 fps` | `{0:0, 1:0, 2:210}` | `5.33 px` / `33.51%` | `13` | PASS / PASS / PASS | [out_master.mp4](file:///C:/Users/AutoMolasFort/.gemini/antigravity/scratch/canal-curiosidades-motion/ep08-sono/out_master.mp4) |
| **EP09** | Internet no fundo do mar | Carimbo nogueira `98% SUBMARINA`: `FIOS FRÁGEIS / SUSTENTAM TODO O PLANETA` | `18.9s` | `567` | `10.02 fps` | `{0:0, 1:0, 2:189}` | `5.33 px` / `40.01%` | `13` | PASS / PASS / PASS | [out_master.mp4](file:///C:/Users/AutoMolasFort/.gemini/antigravity/scratch/canal-curiosidades-motion/ep09-cabos/out_master.mp4) |
| **EP10** | Percepção acelerada do tempo | Manifesto borda dourada: `CRIE DIAS NOVOS / OU OS ANOS VÃO SUMIR` | `20.1s` | `603` | `10.02 fps` | `{0:0, 1:0, 2:201}` | `5.42 px` / `34.56%` | `12` | PASS / PASS / PASS | [out_master.mp4](file:///C:/Users/AutoMolasFort/.gemini/antigravity/scratch/canal-curiosidades-motion/ep10-tempo/out_master.mp4) |

---

## Prévia dos Vídeos Finais (`out_master.mp4`)

### EP06 — O que acontece dentro de um motor a 6.000 RPM?
![EP06 — Motor 6.000 RPM (Look A 10fps)](/C:/Users/AutoMolasFort/.gemini/antigravity/brain/ec7a09c1-14f4-420a-9673-1742e1acc87b/ep06_out_master.mp4)

### EP07 — O segredo escondido nos logos que você vê todo dia
![EP07 — Logos Ocultos (Look A 10fps)](/C:/Users/AutoMolasFort/.gemini/antigravity/brain/ec7a09c1-14f4-420a-9673-1742e1acc87b/ep07_out_master.mp4)

### EP08 — Por que seu corpo paralisa todas as noites?
![EP08 — Paralisia do Sono (Look A 10fps)](/C:/Users/AutoMolasFort/.gemini/antigravity/brain/ec7a09c1-14f4-420a-9673-1742e1acc87b/ep08_out_master.mp4)

### EP09 — A internet não está na nuvem — ela passa no fundo do mar
![EP09 — Cabos Submarinos (Look A 10fps)](/C:/Users/AutoMolasFort/.gemini/antigravity/brain/ec7a09c1-14f4-420a-9673-1742e1acc87b/ep09_out_master.mp4)

### EP10 — Por que o tempo passa mais rápido quando você envelhece?
![EP10 — Percepção do Tempo (Look A 10fps)](/C:/Users/AutoMolasFort/.gemini/antigravity/brain/ec7a09c1-14f4-420a-9673-1742e1acc87b/ep10_out_master.mp4)

---

## Episódio: `ep06-motor`

### Roteiro & Beat Sheet (`SCRIPT_AND_BEATS.md`)

# EP06 — O que acontece dentro de um motor a 6.000 RPM?
**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720×1280 (9:16) | **Modelo:** #8 Corte 3D / Por dentro da máquina

## Narração (VO — PT-BR)
> "Toda vez que você pisa no acelerador, o motor do seu carro explode combustível cinquenta vezes por segundo. Quatro etapas — admissão, compressão, explosão e escape — giram pistões de metal a seis mil rotações por minuto. Você não está apenas dirigindo uma máquina. Você está controlando milhares de explosões por minuto, a centímetros dos seus pés."

## Beat Sheet (10 Beats)
| Beat | Hero Text | Mundo Tátil / Fundo | Entrada Física + Ação | Transição | Foley |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `6.000 RPM` | Grade CRT + tacômetro de arquivo | `Rise Snap`: ponteiro vermelho dispara ao máximo | Speed-Blur Zoom Dive | `thud` |
| **02** | `50x / SEG` | Recorte motor + jornal técnico | `Stop-Motion Swap` (4 folhas manuais automotivos) | Torn-Paper Rip | `shutter` |
| **03** | `ADMISSÃO` | Diagrama técnico cilindro | `Pixel-Exact Torn-Paper Rip` revela câmara | Whip-Pan | `paper_rip` |
| **04** | `COMPRESSÃO` | Foto macro pistão metálico | `1:1 Hollow Portal`: mergulho pelo centro do cilindro | Hollow Portal | `brass_clank` |
| **05** | `EXPLOSÃO` | Papel milimetrado + curva térmica | `Hand-Follow-Path`: caneta traça pico de ignição | Whip-Pan | `pen` |
| **06** | `ESCAPE` | Microfilme P&B válvulas | `Brush Clip-Path Reveal` varre fumaça de exaustão | Z-Rotation Sweep | `whoosh` |
| **07** | `METAL VIVO` | Cortiça + Polaroid pistões | `3D Perspective Toss`: Polaroid cai no quadro | Speed-Blur Zoom Dive | `thud` |
| **08** | `NÃO É SÓ DIRIGIR` | Grade CRT + recorte bloco motor | `Rise Snap`: recorte bloco motor entra firme | Match-Cut | `shutter` |
| **09** | `NO SEU CONTROLE` | Cortiça + 3 Polaroids + fio | Evidências ligam pedal → câmara → virabrequim | Whip-Pan | `crinkle` |
| **10** | `A CENTÍMETROS DOS SEUS PÉS` | Grade CRT escura | `Heavy Drop + 3f #cam Shake`: placa alerta carmesim | Hold dramático 1.2s | `brass_clank` |

### Locução (`audio/vo_script.txt`)

> Toda vez que você pisa no acelerador, o motor do seu carro explode combustível cinquenta vezes por segundo. Quatro etapas — admissão, compressão, explosão e escape — giram pistões de metal a seis mil rotações por minuto. Você não está apenas dirigindo uma máquina. Você está controlando milhares de explosões por minuto, a centímetros dos seus pés.

### Tempos de Corte (`beats_timing.json`)

```json
{
  "episode": "ep06-motor",
  "title": "O que acontece dentro de um motor a 6.000 RPM?",
  "look": "A",
  "fps": 30,
  "grade_fps": 10,
  "duration": 24.0,
  "vo_duration": 22.608,
  "beats": [
    { "id": "s01", "start": 0.0,  "end": 3.0,  "duration": 3.0, "hero": "6.000 RPM",               "seam": "Speed-Blur Zoom Dive" },
    { "id": "s02", "start": 3.0,  "end": 6.6,  "duration": 3.6, "hero": "50x / SEG",               "seam": "Pixel-Exact Torn-Paper Rip" },
    { "id": "s03", "start": 6.6,  "end": 8.7,  "duration": 2.1, "hero": "ADMISSÃO",                "seam": "Whip-Pan" },
    { "id": "s04", "start": 8.7,  "end": 10.8, "duration": 2.1, "hero": "COMPRESSÃO",              "seam": "1:1 Hollow Portal" },
    { "id": "s05", "start": 10.8, "end": 12.6, "duration": 1.8, "hero": "EXPLOSÃO",                "seam": "Whip-Pan" },
    { "id": "s06", "start": 12.6, "end": 14.4, "duration": 1.8, "hero": "ESCAPE",                  "seam": "Z-Rotation Sweep" },
    { "id": "s07", "start": 14.4, "end": 16.5, "duration": 2.1, "hero": "NÃO É SÓ",                "seam": "Speed-Blur Zoom Dive" },
    { "id": "s08", "start": 16.5, "end": 18.6, "duration": 2.1, "hero": "MILHARES",                "seam": "Match-Cut" },
    { "id": "s09", "start": 18.6, "end": 20.7, "duration": 2.1, "hero": "NO SEU CONTROLE",         "seam": "Whip-Pan" },
    { "id": "s10", "start": 20.7, "end": 24.0, "duration": 3.3, "hero": "A CENTÍMETROS DOS PÉS",   "seam": "Final Heavy Drop Hold" }
  ]
}
```

### Textos dos Jornais & Fichas (`broadsheets_cfg.json`)

```json
{
  "sheets": [
    {
      "idx": 1, "bg_rgb": [228, 220, 204], "masthead": "MANUAL MECÂNICO", "subhead": "ARQUIVO AUTOMOTIVO · CICLO OTTO", "year": "ED. TÉCNICA", "kind": "broadsheet",
      "headline": "CINQUENTA EXPLOSÕES POR SEGUNDO NO BLOCO",
      "col1": [
        "Cada giro completo do virabrequim coordena a entrada da mistura ar-combustível, compressão térmica e centelha.",
        "A seis mil rotações por minuto, cada cilindro completa cinquenta ciclos de ignição em apenas um segundo.",
        "Sob altíssima pressão metálica, a energia química é convertida instantaneamente em torque mecânico."
      ],
      "col2": [
        "Sem sincronismo milimétrico de válvulas e bielas, o calor interno fundiria o bloco de liga leve em segundos.",
        "O controle eletrônico moderno ajusta cada disparo em frações de milissegundo conforme o pedal do motorista.",
        "A força que move toneladas nasce de microdetonações confinadas no coração do motor."
      ]
    },
    {
      "idx": 2, "bg_rgb": [216, 208, 192], "masthead": "BOLETIM DE CARGA", "subhead": "TABELA DE ROTAÇÃO · 6.000 RPM", "year": "REGISTRO #06", "kind": "ledger",
      "headline": "CICLO TÉRMICO EM ALTA ROTAÇÃO",
      "rows": [
        ["01 · Rotação Nominal", "6.000", "RPM"],
        ["02 · Giros / Segundo", "100", "HZ"],
        ["03 · Ignições / Seg.", "50", "CICLOS"],
        ["04 · Etapa 01", "ADMISSÃO", "AR"],
        ["05 · Etapa 02", "COMPRESSÃO", "10:1"],
        ["06 · Etapa 03", "EXPLOSÃO", "PICO"],
        ["07 · Etapa 04", "ESCAPE", "GÁS"],
        ["08 · Temp. Câmara", "2.200 °C", "MÁX"],
        ["09 · Veloc. Pistão", "22 m/s", "AÇO"],
        ["10 · Controle Direto", "PEDAL", "SEUS PÉS"]
      ]
    },
    {
      "idx": 3, "bg_rgb": [232, 226, 212], "masthead": "DIÁRIO DE ENGENHARIA", "subhead": "CADERNO DE PROPULSÃO · SÉRIE M", "year": "ED. TÉCNICA", "kind": "broadsheet",
      "headline": "FORÇA BRUTA CONFINADA NO AÇO",
      "col1": [
        "Dentro da câmara fechada, a centelha transforma gotículas atomizadas em frente de chama supersônica.",
        "Cada pistão suporta toneladas de empuxo repetidas dezenas de vezes a cada segundo em estrada aberta."
      ],
      "col2": [
        "Todo esse impacto acontece logo abaixo do painel, separado do motorista apenas por chapas e isolamento.",
        "Dirigir é comandar uma usina de explosões contínuas a centímetros dos próprios pés."
      ]
    },
    {
      "idx": 4, "bg_rgb": [212, 204, 188], "masthead": "DOSSIÊ 6.000 RPM", "subhead": "TELEMETRIA DE CÂMARA · VOL. IV", "year": "REGISTRO #06", "kind": "ledger",
      "headline": "PARÂMETROS DE PRESSÃO INTERNA",
      "rows": [
        ["01 · Pico Pressão", "75 BAR", "ALTO"],
        ["02 · Tempo Ignição", "2 ms", "RÁPIDO"],
        ["03 · Folga Pistão", "0.04 mm", "PRECISO"],
        ["04 · Rotação Crítica", "6.000+", "LIMITE"],
        ["05 · Explosões / Min", "3.000+", "CONTÍNUO"],
        ["06 · Posição Motor", "DIANTEIRA", "PRÓXIMO"]
      ]
    }
  ]
}
```

### Legendas Sincronizadas (`audio/vo_subs.vtt`)

```vtt
1
00:00:00,100 --> 00:00:06,641
Toda vez que você pisa no acelerador, o motor do seu carro explode combustível cinquenta vezes por segundo.

2
00:00:06,591 --> 00:00:14,174
Quatro etapas — admissão, compressão, explosão e escape — giram pistões de metal a seis mil rotações por minuto.

3
00:00:14,174 --> 00:00:17,158
Você não está apenas dirigindo uma máquina.

4
00:00:17,158 --> 00:00:22,547
Você está controlando milhares de explosões por minuto, a centímetros dos seus pés.
```

---

## Episódio: `ep07-marcas`

### Roteiro & Beat Sheet (`SCRIPT_AND_BEATS.md`)

# EP07 — O segredo escondido nos logos que você vê todo dia
**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720×1280 (9:16) | **Modelo:** #9 Design/Logo + #7 Tipografia Cinética

## Narração (VO — PT-BR)
> "As maiores marcas do mundo não gastam milhões em um desenho bonito. Elas escondem gatilhos invisíveis no espaço vazio: uma seta oculta na entrega, um sorriso que promete tudo de A a Z, cores desenhadas para acelerar sua fome. Seu olho acha que só viu um símbolo. Mas seu cérebro já recebeu uma ordem silenciosa."

## Beat Sheet (10 Beats)
| Beat | Hero Text | Mundo Tátil / Fundo | Entrada Física + Ação | Transição | Foley |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `NÃO É ARTE` | Grade CRT tipográfica | `Rise Snap`: estilhaço geométrico + título gigante | Speed-Blur Zoom Dive | `thud` |
| **02** | `MILHÕES` | 4 jornais de publicidade | `Stop-Motion Swap` (4 boletins de branding) + carimbo | Z-Rotation Sweep | `stamp_slam` |
| **03** | `ESPAÇO VAZIO` | Papel milimetrado negativo | `Brush Clip-Path Reveal` destaca figura-fundo | Whip-Pan | `whoosh` |
| **04** | `SETA OCULTA` | Prancha de entrega P&B | `1:1 Hollow Portal`: mergulho pela seta geométrica | Hollow Portal | `shutter` |
| **05** | `DE A A Z` | Curva sorriso desenhada à mão | `Hand-Follow-Path` traça arco amarelo/vermelho A → Z | Torn-Paper Rip | `pen` |
| **06** | `CORES = FOME` | Foto vitrine urbana P&B | `Pixel-Exact Torn-Paper Rip` revela espectro quente | Whip-Pan | `paper_rip` |
| **07** | `GATILHOS` | Cortiça + Polaroid néon/embalagem | `3D Perspective Toss` com tachinha vermelha | Speed-Blur Zoom Dive | `thud` |
| **08** | `SEU OLHO VÊ` | Grade microfilme lupa | `Heavy Drop + 3f #cam Shake`: placa `APENAS UM SÍMBOLO` | Match-Cut | `brass_clank` |
| **09** | `SEU CÉREBRO LÊ` | Cortiça + 3 Polaroids + fio | 3 provas de marca ligadas por fio vermelho | Speed-Blur Zoom Dive | `shutter` |
| **10** | `ORDEM SILENCIOSA` | Papel de manifesto escuro | `Hand-Follow-Path` sublinhado duplo vermelho final | Hold dramático 1.2s | `pen` |

### Locução (`audio/vo_script.txt`)

> As maiores marcas do mundo não gastam milhões em um desenho bonito. Elas escondem gatilhos invisíveis no espaço vazio: uma seta oculta na entrega, um sorriso que promete tudo de A a Z, cores desenhadas para acelerar sua fome. Seu olho acha que só viu um símbolo. Mas seu cérebro já recebeu uma ordem silenciosa.

### Tempos de Corte (`beats_timing.json`)

```json
{
  "episode": "ep07-marcas",
  "title": "O segredo escondido nos logos que você vê todo dia",
  "look": "A",
  "fps": 30,
  "grade_fps": 10,
  "duration": 22.2,
  "vo_duration": 20.712,
  "beats": [
    { "id": "s01", "start": 0.0,  "end": 2.1,  "duration": 2.1, "hero": "NÃO É ARTE",       "seam": "Speed-Blur Zoom Dive" },
    { "id": "s02", "start": 2.1,  "end": 4.5,  "duration": 2.4, "hero": "MILHÕES",          "seam": "Z-Rotation Sweep" },
    { "id": "s03", "start": 4.5,  "end": 6.9,  "duration": 2.4, "hero": "ESPAÇO VAZIO",     "seam": "Whip-Pan" },
    { "id": "s04", "start": 6.9,  "end": 9.0,  "duration": 2.1, "hero": "SETA OCULTA",      "seam": "1:1 Hollow Portal" },
    { "id": "s05", "start": 9.0,  "end": 11.4, "duration": 2.4, "hero": "DE A A Z",         "seam": "Pixel-Exact Torn-Paper Rip" },
    { "id": "s06", "start": 11.4, "end": 14.1, "duration": 2.7, "hero": "CORES = FOME",     "seam": "Whip-Pan" },
    { "id": "s07", "start": 14.1, "end": 16.2, "duration": 2.1, "hero": "SEU OLHO VÊ",      "seam": "Speed-Blur Zoom Dive" },
    { "id": "s08", "start": 16.2, "end": 18.0, "duration": 1.8, "hero": "SÓ UM SÍMBOLO?",   "seam": "Match-Cut" },
    { "id": "s09", "start": 18.0, "end": 19.8, "duration": 1.8, "hero": "SEU CÉREBRO LÊ",   "seam": "Speed-Blur Zoom Dive" },
    { "id": "s10", "start": 19.8, "end": 22.2, "duration": 2.4, "hero": "ORDEM SILENCIOSA", "seam": "Final Hand-Follow Double Underline" }
  ]
}
```

### Textos dos Jornais & Fichas (`broadsheets_cfg.json`)

```json
{
  "sheets": [
    {
      "idx": 1, "bg_rgb": [226, 218, 200], "masthead": "GAZETA DE DESIGN", "subhead": "SEMIÓTICA COMERCIAL · N.º 07", "year": "ED. ESPECIAL", "kind": "broadsheet",
      "headline": "O QUE OS LOGOS ESCONDEM À VISTA DE TODOS",
      "col1": [
        "Identidades visuais de grandes corporações são projetadas com engenharia perceptiva, não apenas estética.",
        "Espaços negativos funcionam como mensagens subliminares de velocidade, precisão e movimento contínuo."
      ],
      "col2": [
        "Setas ocultas entre letras treinam o olho a ler eficiência antes mesmo de decifrar o nome da empresa.",
        "O gasto milionário compra um atalho neural repetido milhares de vezes no cotidiano."
      ]
    },
    {
      "idx": 2, "bg_rgb": [214, 206, 188], "masthead": "MANUAL DE MARCAS", "subhead": "TABELA DE GATILHOS VISUAIS", "year": "ED. ESPECIAL", "kind": "ledger",
      "headline": "ELEMENTOS QUE MOLDAM DECISÕES",
      "rows": [
        ["01 · Espaço Vazio", "SETA OCULTA", "DIREÇÃO"],
        ["02 · Arco Inferior", "DE A A Z", "PROMESSA"],
        ["03 · Vermelho Vivo", "URGÊNCIA", "APETITE"],
        ["04 · Amarelo Ouro", "ENERGIA", "IMPULSO"],
        ["05 · Simetria Pura", "CONFIANÇA", "CONTROLE"],
        ["06 · Repetição", "HÁBITO", "OBEDIÊNCIA"]
      ]
    },
    {
      "idx": 3, "bg_rgb": [230, 224, 210], "masthead": "DIÁRIO PUBLICITÁRIO", "subhead": "NEUROPSICOLOGIA DO CONSUMO", "year": "ED. ESPECIAL", "kind": "broadsheet",
      "headline": "CORES DESENHADAS PARA ACELERAR A FOME",
      "col1": [
        "Combinações de vermelho e amarelo elevam levemente o estado de alerta e estímulo visual em segundos.",
        "Redes globais usam curvas suaves e contrastes quentes para reduzir a hesitação diante da vitrine."
      ],
      "col2": [
        "Quando você acredita estar apenas olhando um letreiro simples, seu cérebro já classificou a oferta.",
        "Cada forma simples foi lapidada para disparar uma ordem silenciosa."
      ]
    },
    {
      "idx": 4, "bg_rgb": [210, 202, 184], "masthead": "DOSSIÊ PERCEPTIVO", "subhead": "ARQUIVO DE IDENTIDADE · VOL. VII", "year": "ED. ESPECIAL", "kind": "ledger",
      "headline": "AUDITORIA DE IMPACTO VISUAL",
      "rows": [
        ["01 · Tempo Leitura", "13 ms", "INSTANTÂNEO"],
        ["02 · Figura-Fundo", "GESTALT", "OCULTO"],
        ["03 · Arco de Marca", "SORRISO", "AFETO"],
        ["04 · Paleta Quente", "IMPULSO", "FOME"],
        ["05 · Consciência", "BAIXA", "INVISÍVEL"],
        ["06 · Resultado", "ORDEM", "SILENCIOSA"]
      ]
    }
  ]
}
```

### Legendas Sincronizadas (`audio/vo_subs.vtt`)

```vtt
1
00:00:00,100 --> 00:00:04,460
As maiores marcas do mundo não gastam milhões em um desenho bonito.

2
00:00:04,410 --> 00:00:14,339
Elas escondem gatilhos invisíveis no espaço vazio: uma seta oculta na entrega, um sorriso que promete tudo de A a Z, cores desenhadas para acelerar sua fome.

3
00:00:14,339 --> 00:00:17,122
Seu olho acha que só viu um símbolo.

4
00:00:17,122 --> 00:00:20,648
Mas seu cérebro já recebeu uma ordem silenciosa.
```

---

## Episódio: `ep08-sono`

### Roteiro & Beat Sheet (`SCRIPT_AND_BEATS.md`)

# EP08 — Por que seu corpo paralisa todas as noites?
**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720×1280 (9:16) | **Modelo:** #4 Biologia Visceral

## Narração (VO — PT-BR)
> "Todas as noites, quando você entra no sono profundo, o seu cérebro desliga os seus músculos de propósito. É uma trava biológica para impedir você de encenar os próprios sonhos. O terror acontece quando a mente acorda antes do corpo destravar. Você abre os olhos totalmente acordado — preso dentro de si mesmo."

## Beat Sheet (10 Beats)
| Beat | Hero Text | Mundo Tátil / Fundo | Entrada Física + Ação | Transição | Foley |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `PARALISADO` | Olho macro + flash CRT | `Rise Snap`: pupila dilatando em 10fps | Speed-Blur Zoom Dive | `thud` |
| **02** | `SONO PROFUNDO` | EEG papel milimetrado | `Hand-Follow-Path`: traço delta cai para linha lenta | Whip-Pan | `pen` |
| **03** | `TRAVA` | Diagrama tronco cerebral | `Heavy Drop + 3f #cam Shake`: selo `ATONIA MUSCULAR` | Z-Rotation Sweep | `brass_clank` |
| **04** | `PROTEÇÃO` | Quarto noturno P&B | `1:1 Hollow Portal` pela fresta da porta escura | Hollow Portal | `whoosh` |
| **05** | `O TERROR` | 4 laudos neurológicos | `Stop-Motion Swap` (4 fichas clínicas) | Torn-Paper Rip | `shutter` |
| **06** | `MENTE ACORDA` | Microfilme atividade alfa | `Pixel-Exact Torn-Paper Rip` rompe o sono | Whip-Pan | `paper_rip` |
| **07** | `CORPO TRAVADO` | Cortiça + Polaroid silhueta | `3D Perspective Toss` com tachinha | Speed-Blur Zoom Dive | `thud` |
| **08** | `OLHOS ABERTOS` | Olho macro invertido | `Brush Clip-Path Reveal` varre pálpebra | Match-Cut | `shutter` |
| **09** | `ACORDADO` | Cortiça + 3 Polaroids clínica | Trava cerebral → músculo imóvel → olho desperto | Speed-Blur Zoom Dive | `crinkle` |
| **10** | `PRESO EM SI MESMO` | Vinheta íris fechando | Contração escura de íris crava veredito final | Hold dramático 1.2s | `thud` |

### Locução (`audio/vo_script.txt`)

> Todas as noites, quando você entra no sono profundo, o seu cérebro desliga os seus músculos de propósito. É uma trava biológica para impedir você de encenar os próprios sonhos. O terror acontece quando a mente acorda antes do corpo destravar. Você abre os olhos totalmente acordado — preso dentro de si mesmo.

### Tempos de Corte (`beats_timing.json`)

```json
{
  "episode": "ep08-sono",
  "title": "Por que seu corpo paralisa todas as noites?",
  "look": "A",
  "fps": 30,
  "grade_fps": 10,
  "duration": 21.0,
  "vo_duration": 19.704,
  "beats": [
    { "id": "s01", "start": 0.0,  "end": 2.4,  "duration": 2.4, "hero": "PARALISADO",      "seam": "Speed-Blur Zoom Dive" },
    { "id": "s02", "start": 2.4,  "end": 4.5,  "duration": 2.1, "hero": "SONO PROFUNDO",   "seam": "Whip-Pan" },
    { "id": "s03", "start": 4.5,  "end": 6.6,  "duration": 2.1, "hero": "TRAVA",           "seam": "Z-Rotation Sweep" },
    { "id": "s04", "start": 6.6,  "end": 9.0,  "duration": 2.4, "hero": "PROTEÇÃO",        "seam": "1:1 Hollow Portal" },
    { "id": "s05", "start": 9.0,  "end": 11.4, "duration": 2.4, "hero": "O TERROR",        "seam": "Pixel-Exact Torn-Paper Rip" },
    { "id": "s06", "start": 11.4, "end": 13.5, "duration": 2.1, "hero": "MENTE ACORDA",    "seam": "Whip-Pan" },
    { "id": "s07", "start": 13.5, "end": 15.6, "duration": 2.1, "hero": "CORPO TRAVADO",   "seam": "Speed-Blur Zoom Dive" },
    { "id": "s08", "start": 15.6, "end": 17.4, "duration": 1.8, "hero": "OLHOS ABERTOS",   "seam": "Match-Cut" },
    { "id": "s09", "start": 17.4, "end": 18.9, "duration": 1.5, "hero": "ACORDADO",        "seam": "Speed-Blur Zoom Dive" },
    { "id": "s10", "start": 18.9, "end": 21.0, "duration": 2.1, "hero": "PRESO EM SI MESMO","seam": "Final Dark Iris Squeeze Hold" }
  ]
}
```

### Textos dos Jornais & Fichas (`broadsheets_cfg.json`)

```json
{
  "sheets": [
    {
      "idx": 1, "bg_rgb": [226, 218, 202], "masthead": "ARQUIVO NEUROLÓGICO", "subhead": "SONO REM & ATONIA · N.º 08", "year": "CLÍNICO", "kind": "broadsheet",
      "headline": "DESLIGAMENTO MOTOR DURANTE O SONO REM",
      "col1": [
        "No estágio REM, o tronco encefálico bloqueia os neurônios motores da medula espinhal de forma deliberada.",
        "Essa interrupção evita que o corpo reproduza movimentos bruscos e perigosos enquanto você sonha."
      ],
      "col2": [
        "Quando ocorre uma falha de sincronia ao despertar, o córtex consciente retorna antes da liberação motora.",
        "O indivíduo fica desperto com os olhos abertos, incapaz de mover um músculo sequer."
      ]
    },
    {
      "idx": 2, "bg_rgb": [214, 206, 190], "masthead": "LAUDO DO SONO", "subhead": "TABELA DE ATIVIDADE CORTICAL", "year": "CLÍNICO", "kind": "ledger",
      "headline": "DISSOCIAÇÃO MENTE E CORPO",
      "rows": [
        ["01 · Fase Crítica", "SONO REM", "ATIVO"],
        ["02 · Gaba / Glicina", "BLOQUEIO", "MEDULA"],
        ["03 · Tônus Muscular", "ZERO", "PARALISIA"],
        ["04 · Córtex Frontal", "ALFA", "ACORDADO"],
        ["05 · Piscar / Olhar", "LIVRE", "PRESO"],
        ["06 · Sensação Real", "PÂNICO", "IMÓVEL"]
      ]
    },
    {
      "idx": 3, "bg_rgb": [230, 224, 212], "masthead": "BOLETIM CLÍNICO", "subhead": "ESTUDOS DO TRONCO CEREBRAL", "year": "CLÍNICO", "kind": "broadsheet",
      "headline": "UMA TRAVA BIOLÓGICA DE SEGURANÇA",
      "col1": [
        "Sem a atonia muscular noturna, nossos sonhos vívidos se transformariam em ações físicas imediatas no quarto.",
        "O cérebro desliga o circuito motor voluntário todas as noites como mecanismo protetor automático."
      ],
      "col2": [
        "O terror nasce nos segundos em que a mente já desperta antes de o corpo destravar o sinal.",
        "Preso em si mesmo, o observador sente o quarto real mas não responde aos comandos."
      ]
    },
    {
      "idx": 4, "bg_rgb": [210, 202, 186], "masthead": "DOSSIÊ REM", "subhead": "SÍNTESE POLISSONOGRÁFICA · VOL. VIII", "year": "CLÍNICO", "kind": "ledger",
      "headline": "CRONOLOGIA DO DESPERTAR PRESO",
      "rows": [
        ["01 · Início Ciclo", "90 MIN", "SONO"],
        ["02 · Trava Motora", "100%", "ATIVA"],
        ["03 · Despertar", "PRECOCE", "MENTE"],
        ["04 · Corpo Físico", "TRAVADO", "ATONIA"],
        ["05 · Duração Média", "20–90 s", "AGUDO"],
        ["06 · Estado", "PRESO", "EM SI"]
      ]
    }
  ]
}
```

### Legendas Sincronizadas (`audio/vo_subs.vtt`)

```vtt
1
00:00:00,100 --> 00:00:06,535
Todas as noites, quando você entra no sono profundo, o seu cérebro desliga os seus músculos de propósito.

2
00:00:06,485 --> 00:00:10,849
É uma trava biológica para impedir você de encenar os próprios sonhos.

3
00:00:10,849 --> 00:00:15,082
O terror acontece quando a mente acorda antes do corpo destravar.

4
00:00:15,082 --> 00:00:19,658
Você abre os olhos totalmente acordado — preso dentro de si mesmo.
```

---

## Episódio: `ep09-cabos`

### Roteiro & Beat Sheet (`SCRIPT_AND_BEATS.md`)

# EP09 — A internet não está na nuvem — ela passa no fundo do mar
**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720×1280 (9:16) | **Modelo:** #5 Infraestrutura Oculta & Escala

## Narração (VO — PT-BR)
> "Quando você manda uma mensagem para o outro lado do mundo, ela não viaja por satélites no espaço. Noventa e oito por cento da internet atravessa cabos de fibra óptica da grossura de uma mangueira no fundo escuro do oceano. Todo o mundo moderno depende de fios frágeis que quase ninguém sabe que existem."

## Beat Sheet (10 Beats)
| Beat | Hero Text | Mundo Tátil / Fundo | Entrada Física + Ação | Transição | Foley |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `NÃO É NUVEM` | Grade radar CRT escura | `Rise Snap` risca mito da nuvem em vermelho | Speed-Blur Zoom Dive | `thud` |
| **02** | `SEM SATÉLITE` | Satélite espacial P&B | `Brush Clip-Path Reveal` apaga órbita espacial | Z-Rotation Sweep | `whoosh` |
| **03** | `98% SUBMARINA` | 4 mapas/boletins marítimos | `Stop-Motion Swap` (4 tabelas de tráfego global) | Whip-Pan | `shutter` |
| **04** | `FUNDO DO MAR` | Abismo oceânico escuro | `1:1 Hollow Portal` mergulha no abismo atlântico | Hollow Portal | `whoosh` |
| **05** | `FIBRA ÓPTICA` | Carta náutica submarina | `Hand-Follow-Path` traça rota transoceânica | Torn-Paper Rip | `pen` |
| **06** | `FINO COMO MANGUEIRA` | Seção transversal fibra | `Pixel-Exact Torn-Paper Rip` revela núcleo de vidro | Whip-Pan | `paper_rip` |
| **07** | `ABISMO ESCURO` | Cortiça + Polaroid navio lança-cabo | `3D Perspective Toss` com tachinha | Speed-Blur Zoom Dive | `thud` |
| **08** | `MUNDO MODERNO` | Recorte globo P&B | `Heavy Drop + 3f #cam Shake`: placa `98% VULNERÁVEL` | Match-Cut | `brass_clank` |
| **09** | `SEUS DADOS AQUI` | Cortiça + 3 Polaroids oceano | Navio → fibra → mapa intercontinental | Speed-Blur Zoom Dive | `shutter` |
| **10** | `FIOS FRÁGEIS` | Grade CRT limpa | Impacto `walnut_stamp`: `SUSTENTAM O PLANETA` | Hold dramático 1.2s | `stamp_slam` |

### Locução (`audio/vo_script.txt`)

> Quando você manda uma mensagem para o outro lado do mundo, ela não viaja por satélites no espaço. Noventa e oito por cento da internet atravessa cabos de fibra óptica da grossura de uma mangueira no fundo escuro do oceano. Todo o mundo moderno depende de fios frágeis que quase ninguém sabe que existem.

### Tempos de Corte (`beats_timing.json`)

```json
{
  "episode": "ep09-cabos",
  "title": "EP09 — A internet não está na nuvem — ela passa no fundo do mar",
  "fps": 30,
  "look": "A",
  "vo_duration": 17.64,
  "last_word_end": 17.57,
  "total_duration": 18.9,
  "total_frames": 567,
  "clips": [
    { "id": "s01", "start": 0.0,    "duration": 2.4, "beat": "01 NAO E NUVEM",        "transition_in": "Hard Cut" },
    { "id": "s02", "start": 2.3996, "duration": 2.1, "beat": "02 SEM SATELITE",       "transition_in": "Speed-Blur Zoom" },
    { "id": "s03", "start": 4.4996, "duration": 1.8, "beat": "03 98% SUBMARINA",      "transition_in": "Z-Rotation Sweep" },
    { "id": "s04", "start": 6.2996, "duration": 2.1, "beat": "04 FUNDO DO MAR",       "transition_in": "Whip-Pan" },
    { "id": "s05", "start": 8.3996, "duration": 2.1, "beat": "05 FIBRA OPTICA",       "transition_in": "1:1 Hollow Portal" },
    { "id": "s06", "start": 10.4996,"duration": 1.8, "beat": "06 FINO MANGUEIRA",     "transition_in": "Pixel-Exact Torn-Paper Rip" },
    { "id": "s07", "start": 12.2996,"duration": 1.5, "beat": "07 ABISMO ESCURO",      "transition_in": "Whip-Pan" },
    { "id": "s08", "start": 13.7996,"duration": 1.8, "beat": "08 MUNDO MODERNO",      "transition_in": "Speed-Blur Zoom" },
    { "id": "s09", "start": 15.5996,"duration": 1.5, "beat": "09 SEUS DADOS AQUI",    "transition_in": "Match-Cut" },
    { "id": "s10", "start": 17.0996,"duration": 1.8, "beat": "10 FIOS FRAGEIS",       "transition_in": "Speed-Blur Zoom" }
  ],
  "gate2_timestamps": [0.45, 1.8, 2.7, 3.6, 4.3, 4.95, 5.7, 6.6, 7.5, 8.25, 8.85, 9.6, 10.35, 10.65, 11.4, 12.6, 13.35, 14.1, 14.85, 15.9, 16.65, 17.4, 17.9, 18.6]
}
```

### Textos dos Jornais & Fichas (`broadsheets_cfg.json`)

```json
{
  "sheets": [
    {
      "idx": 1, "bg_rgb": [224, 216, 200], "masthead": "RELATÓRIO TELECOM", "subhead": "ROTA TRANSATLÂNTICA · N.º 09", "year": "DADOS", "kind": "broadsheet",
      "headline": "O TRÁFEGO GLOBAL NÃO PASSA PELO ESPAÇO",
      "col1": [
        "Satélites respondem por uma fração mínima das comunicações globais em função da latência e da largura de banda limitada.",
        "Quase todo sinal financeiro, bancário e de vídeo cruza o planeta pelo leito oceânico profundo."
      ],
      "col2": [
        "Cabos submarinos transportam 98% dos dados internacionais em feixes de vidro mais finos que um fio de cabelo.",
        "Mais de 500 rotas ativas conectam continentes inteiros a milhares de metros abaixo da superfície."
      ]
    },
    {
      "idx": 2, "bg_rgb": [212, 204, 188], "masthead": "ATLAS SUBMARINO", "subhead": "TABELA DE TRÁFEGO INTERCONTINENTAL", "year": "98%", "kind": "ledger",
      "headline": "COMPARATIVO DE TRANSPORTE GLOBAL",
      "rows": [
        ["01 · Fibra Submarina", "98,0%", "DOMINANTE"],
        ["02 · Satélites Órbita", "< 2,0%", "AUXILIAR"],
        ["03 · Profundidade Máx.", "8.000 m", "ABISSAL"],
        ["04 · Diâmetro Externo", "17–22 mm", "MANGUEIRA"],
        ["05 · Núcleo Óptico", "0,125 mm", "VIDRO"],
        ["06 · Velocidade Luz", "200.000 km/s", "CONTÍNUA"]
      ]
    },
    {
      "idx": 3, "bg_rgb": [228, 220, 206], "masthead": "ARQUIVO OCEÂNICO", "subhead": "ENGENHARIA DE CABOS · VOL. IX", "year": "MAR", "kind": "broadsheet",
      "headline": "UMA MANGUEIRA NO ESCURO ABISSAL",
      "col1": [
        "Longe da costa, o cabo dispensa armadura pesada e possui apenas a grossura de uma mangueira comum de jardim.",
        "Dentro da capa de polietileno correm fibras de sílica pura protegidas por gel e tubo de cobre."
      ],
      "col2": [
        "Cada fio de vidro carrega dezenas de terabits por segundo entre continentes através de pulsos de laser.",
        "Navios especializados lançam quilômetros de linha sobre cânions e planícies no fundo do mar."
      ]
    },
    {
      "idx": 4, "bg_rgb": [216, 208, 192], "masthead": "DOSSIÊ INFRAESTRUTURA", "subhead": "VULNERABILIDADE SUBMARINA · N.º 09", "year": "CRÍTICO", "kind": "ledger",
      "headline": "A REDE QUE SUSTENTA O PLANETA",
      "rows": [
        ["01 · Extensão Total", "1,4 MI km", "GLOBAL"],
        ["02 · Cabos Ativos", "> 550", "EM USO"],
        ["03 · Pressão Fundo", "800 atm", "EXTREMA"],
        ["04 · Risco Âncoras", "ALTO", "COSTEIRO"],
        ["05 · Reparo Navio", "SEMANAS", "OCEANO"],
        ["06 · Dependência", "TOTAL", "MUNDO"]
      ]
    }
  ]
}
```

### Legendas Sincronizadas (`audio/vo_subs.vtt`)

```vtt
1
00:00:00,100 --> 00:00:06,005
Quando você manda uma mensagem para o outro lado do mundo, ela não viaja por satélites no espaço.

2
00:00:05,955 --> 00:00:12,700
Noventa e oito por cento da internet atravessa cabos de fibra óptica da grossura de uma mangueira no fundo escuro do oceano.

3
00:00:12,700 --> 00:00:17,570
Todo o mundo moderno depende de fios frágeis que quase ninguém sabe que existem.
```

---

## Episódio: `ep10-tempo`

### Roteiro & Beat Sheet (`SCRIPT_AND_BEATS.md`)

# EP10 — Por que o tempo passa mais rápido quando você envelhece?
**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720×1280 (9:16) | **Modelo:** #6 Psicologia / Filosofia Dramática

## Narração (VO — PT-BR)
> "Aos dez anos, um único ano era dez por cento de tudo o que você já tinha vivido. Aos quarenta, o mesmo ano vira apenas dois por cento — e o cérebro para de gravar rotinas repetidas. O tempo nunca acelerou de verdade. O que encolheu foi o número de dias novos que você ainda se permite viver."

## Beat Sheet (10 Beats)
| Beat | Hero Text | Mundo Tátil / Fundo | Entrada Física + Ação | Transição | Foley |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | `10 ANOS` | Grade CRT + cronômetro | `Rise Snap`: `10% DA SUA VIDA` | Speed-Blur Zoom Dive | `thud` |
| **02** | `40 ANOS` | Papel logarítmico | `Hand-Follow-Path`: curva desaba de `10%` → `2,5%` | Whip-Pan | `pen` |
| **03** | `2% APENAS` | 4 páginas de calendário/jornal | `Stop-Motion Swap` (4 folhas de almanaque) | Z-Rotation Sweep | `shutter` |
| **04** | `ROTINA REPETIDA` | Relógio analógico antigo | `1:1 Hollow Portal` pelo mostrador do relógio | Hollow Portal | `whoosh` |
| **05** | `CÉREBRO DESLIGA` | Papel milimetrado memória | Espiral de dias repetidos com carimbo `IGUAL` | Torn-Paper Rip | `stamp_slam` |
| **06** | `NUNCA ACELEROU` | Microfilme pêndulo P&B | `Pixel-Exact Torn-Paper Rip` desmente ilusão | Whip-Pan | `paper_rip` |
| **07** | `O QUE ENCOLHEU` | Cortiça + Polaroid infância | `3D Perspective Toss`: Polaroid marcada | Speed-Blur Zoom Dive | `thud` |
| **08** | `DIAS NOVOS` | Grade CRT + barras comparativas | `Heavy Drop + 3f #cam Shake`: comparação 10 vs 40 | Match-Cut | `brass_clank` |
| **09** | `VOCÊ ESCOLHE` | Cortiça + 3 Polaroids jornadas | 3 registros de vida nova conectados por fio | Speed-Blur Zoom Dive | `shutter` |
| **10** | `CRIE DIAS NOVOS` | Manifesto borda dourada | `Instant Print-In` + pulso de segundos final | Hold dramático 1.2s | `thud` |

### Locução (`audio/vo_script.txt`)

> Aos dez anos, um único ano era dez por cento de tudo o que você já tinha vivido. Aos quarenta, o mesmo ano vira apenas dois por cento — e o cérebro para de gravar rotinas repetidas. O tempo nunca acelerou de verdade. O que encolheu foi o número de dias novos que você ainda se permite viver.

### Tempos de Corte (`beats_timing.json`)

```json
{
  "episode": "ep10-tempo",
  "title": "EP10 — Por que o tempo passa mais rápido quando você envelhece?",
  "fps": 30,
  "look": "A",
  "vo_duration": 18.96,
  "last_word_end": 18.915,
  "total_duration": 20.1,
  "total_frames": 603,
  "clips": [
    { "id": "s01", "start": 0.0,    "duration": 2.4, "beat": "01 10 ANOS",          "transition_in": "Hard Cut" },
    { "id": "s02", "start": 2.3996, "duration": 2.4, "beat": "02 40 ANOS",          "transition_in": "Speed-Blur Zoom" },
    { "id": "s03", "start": 4.7996, "duration": 1.8, "beat": "03 2% APENAS",        "transition_in": "Whip-Pan" },
    { "id": "s04", "start": 6.5996, "duration": 2.1, "beat": "04 ROTINA REPETIDA",  "transition_in": "Z-Rotation Sweep" },
    { "id": "s05", "start": 8.6996, "duration": 2.1, "beat": "05 CEREBRO DESLIGA",  "transition_in": "1:1 Hollow Portal" },
    { "id": "s06", "start": 10.7996,"duration": 1.8, "beat": "06 NUNCA ACELEROU",   "transition_in": "Pixel-Exact Torn-Paper Rip" },
    { "id": "s07", "start": 12.5996,"duration": 1.8, "beat": "07 O QUE ENCOLHEU",   "transition_in": "Whip-Pan" },
    { "id": "s08", "start": 14.3996,"duration": 2.1, "beat": "08 DIAS NOVOS",       "transition_in": "Speed-Blur Zoom" },
    { "id": "s09", "start": 16.4996,"duration": 1.5, "beat": "09 VOCE ESCOLHE",     "transition_in": "Match-Cut" },
    { "id": "s10", "start": 17.9996,"duration": 2.1, "beat": "10 CRIE DIAS NOVOS",  "transition_in": "Speed-Blur Zoom" }
  ],
  "gate2_timestamps": [0.45, 1.8, 2.7, 3.45, 4.5, 5.1, 6.0, 6.9, 7.8, 8.55, 9.15, 10.05, 10.65, 10.95, 11.7, 13.05, 13.8, 14.7, 15.6, 16.8, 17.55, 18.3, 19.05, 19.8]
}
```

### Textos dos Jornais & Fichas (`broadsheets_cfg.json`)

```json
{
  "sheets": [
    {
      "idx": 1, "bg_rgb": [224, 216, 200], "masthead": "ARQUIVO COGNITIVO", "subhead": "PERCEPÇÃO PROPORCIONAL · N.º 10", "year": "MEMÓRIA", "kind": "broadsheet",
      "headline": "POR QUE A INFÂNCIA PARECIA ETERNA",
      "col1": [
        "Para uma criança de dez anos, doze meses representam um décimo inteiro de toda a experiência acumulada na vida.",
        "Cada mês traz rostos, sabores e descobertas inéditas que o hipocampo grava em alta densidade."
      ],
      "col2": [
        "Aos quarenta anos, o mesmo calendário equivale a apenas dois por cento de todo o repertório vivido.",
        "Sem surpresas, o cérebro comprime dias idênticos em blocos vazios e cria a ilusão de aceleração."
      ]
    },
    {
      "idx": 2, "bg_rgb": [212, 204, 188], "masthead": "ALMANAQUE TEMPORAL", "subhead": "TABELA DE FRAÇÃO DE VIDA", "year": "2%", "kind": "ledger",
      "headline": "PESO DE UM ÚNICO ANO NA MEMÓRIA",
      "rows": [
        ["01 · Idade 05 anos", "20,0%", "IMENSO"],
        ["02 · Idade 10 anos", "10,0%", "LONGO"],
        ["03 · Idade 20 anos", "5,0%", "MÉDIO"],
        ["04 · Idade 30 anos", "3,3%", "CURTO"],
        ["05 · Idade 40 anos", "2,5%", "RÁPIDO"],
        ["06 · Rotina Fixa", "COMPRIMIDO", "APAGADO"]
      ]
    },
    {
      "idx": 3, "bg_rgb": [228, 220, 206], "masthead": "DIÁRIO NEUROLÓGICO", "subhead": "CODIFICAÇÃO DE NOVIDADE · VOL. X", "year": "ROTINA", "kind": "broadsheet",
      "headline": "O CÉREBRO DESCARTA DIAS REPETIDOS",
      "col1": [
        "Trajetos automáticos, tarefas idênticas e horários fixos consomem mínima atenção consciente do córtex.",
        "Sem novos marcos visuais, semanas inteiras não deixam rastros distintos ao olhar para trás."
      ],
      "col2": [
        "A velocidade do relógio jamais mudou: os segundos mantêm exatamente a mesma duração física.",
        "O que diminuiu drasticamente foi a quantidade de experiências novas registradas por semana."
      ]
    },
    {
      "idx": 4, "bg_rgb": [216, 208, 192], "masthead": "SUMÁRIO FINAL", "subhead": "ARQUITETURA DA MEMÓRIA · N.º 10", "year": "ESCOLHA", "kind": "ledger",
      "headline": "COMO EXPANDIR O PRÓPRIO TEMPO",
      "rows": [
        ["01 · Relógio Físico", "60 s / min", "FIXO"],
        ["02 · Rotina Repetida", "ZERO MARCOS", "SUMIÇO"],
        ["03 · Novidade Real", "ALTA CARGA", "REGISTRO"],
        ["04 · Fator Chave", "SURPRESA", "DENSIDADE"],
        ["05 · Idade 40+", "2% / ANO", "ALERTA"],
        ["06 · Decisão Atual", "DIAS NOVOS", "SEU TEMPO"]
      ]
    }
  ]
}
```

### Legendas Sincronizadas (`audio/vo_subs.vtt`)

```vtt
1
00:00:00,100 --> 00:00:05,250
Aos dez anos, um único ano era dez por cento de tudo o que você já tinha vivido.

2
00:00:05,200 --> 00:00:11,804
Aos quarenta, o mesmo ano vira apenas dois por cento — e o cérebro para de gravar rotinas repetidas.

3
00:00:11,804 --> 00:00:14,528
O tempo nunca acelerou de verdade.

4
00:00:14,528 --> 00:00:18,915
O que encolheu foi o número de dias novos que você ainda se permite viver.
```

---
