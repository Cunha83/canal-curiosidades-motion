# 02 — Blueprint, Arquitetura Look A & Pipeline de Produção

Visão completa da engenharia do projeto `canal-curiosidades-motion`: direção visual **Look A (10fps Editorial Archival CRT)**, padronização técnica, portões de auditoria visual (`Gate 1`, `Gate 2`, `Gate 3`), rotação das 5 mecânicas de encerramento dramático e ferramentas de automação.

---

## README.md do Projeto

# Canal de Curiosidades & Variedades — Documentary Collage Motion

Canal de curiosidades e variedades em vídeos verticais **9:16** (`720×1280`), em Português (`PT-BR`), estilizados em **Look A (10fps Editorial Archival CRT)** com scanlines, granulação de arquivo e mixagem de foley + narração neural (`pt-BR-AntonioNeural`).

## Estrutura do Projeto

- [`BLUEPRINT.md`](BLUEPRINT.md): Regras visuais, diretrizes Look A, cadência `mod3`, e padrões de roteiro e encerramento das Temporadas 1 e 2.
- `shared_tools/`: Ferramentas compartilhadas de busca de acervo público (`commons_fetcher.py`) e composição de superfícies, jornais de época e folhas de auditoria (`studio_helpers.py`).

## Episódios Produzidos

### Temporada 1 (Pilotos)
1. `ep01-susto/` — Por que seu cérebro congela por 0,3s quando você leva um susto
2. `ep02-aviao/` — Como um avião de 400 toneladas fica preso no ar?
3. `ep03-efeito-porta/` — O motivo real pelo qual você esquece o que ia fazer ao passar por uma porta
4. `ep04-dinheiro/` — Por que um pedaço de papel sem valor compra tudo ao seu redor?
5. `ep05-som-espaco/` — O som mais assustador que a NASA já gravou no espaço profundo

### Temporada 2 (Clímax e Posicionamento Dramático)
6. `ep06-motor/` — O que acontece dentro de um motor a 6.000 RPM?
7. `ep07-marcas/` — O segredo escondido nos logos que você vê todo dia
8. `ep08-sono/` — Por que seu corpo paralisa todas as noites?
9. `ep09-cabos/` — A internet não está na nuvem — ela passa no fundo do mar
10. `ep10-tempo/` — Por que o tempo passa mais rápido quando você envelhece?

Cada pasta de episódio contém `SCRIPT_AND_BEATS.md`, `beats_timing.json`, composições HTML/GSAP (`index.html` + `compositions/s01..s10.html`), ativos gráficos (`assets/`), faixas de áudio (`audio/`), relatórios de auditoria visual (`audit/gate1_sheet.png`, `gate2_sheet.png`, `gate3_sheet.png`, `gate3_seams.png`) e a entrega master renderizada (`out_master.mp4`).

---

## BLUEPRINT.md — Regras de Produção & Direção de Arte

# Canal de Curiosidades & Variedades — Documentary Collage Motion

## 1. Identidade & Sistema Visual
- **Idioma:** Português (BR)
- **Formato:** YouTube Shorts / Reels / TikTok (`9:16`, `720×1280`, renderizado a `30fps` com `data-motion-blur="on"` e pós-processado para **Look A — 10fps Editorial Archival CRT**)
- **Estilo:** Faceless, alta energia, física tátil (recortes fotográficos, arquivo 35mm P&B, props 3D PBR, tipografia cinética gigante, Foley sincronizado a `-14 LUFS`).
- **Cadência:** 10 a 14 beats visuais por vídeo de 28–35s (`1.6s–2.6s` por beat; `0.20s–0.28s` em Match-Cut Montages).
- **Regra Anti-Slop:** Zero slides estáticos, zero caixas de texto genéricas, máximo 1–3 palavras ou 1 número âncora por beat.

---

## 2. Os 5 Ganchos Mais Virais (Modelados do Top 10)

### Gancho #1 — Visceral / Corpo Humano *(Modelo: #4 Zack D. Films)*
- **Título:** *"O que acontece no seu cérebro quando você leva um susto?"*
- **Por que viraliza:** Pergunta visceral + resposta imediata no 1º segundo (sem introdução).
- **Gancho (0.0s–2.0s):** Alarme/flash CRT + recorte fotográfico de pupila dilatando + `Heavy Drop` de um peso de latão na balança.
- **Metáfora Física:** Amígdala como um interruptor vermelho sendo acionado; adrenalina como carimbo de tinta vermelha batendo no papel.

### Gancho #2 — Engenharia / "Como Funciona" *(Modelo: #8 Animagraffs + #4)*
- **Título:** *"Por que um avião de 400 toneladas não cai na turbulência?"*
- **Por que viraliza:** Medo universal + curiosidade técnica ("como funciona por dentro").
- **Gancho (0.0s–2.0s):** Foto de asa de avião tremendo + `3D Perspective Toss` + número gigante `400t`.
- **Metáfora Física:** Régua/asa flexível dobrando sob pressão + recorte de jornal rasgando ao meio (`Torn-Paper Rip`) para mostrar a sustentação do ar.

### Gancho #3 — Psicologia / Contraintuitivo *(Modelo: #6 RSA Animate + #7 Tipografia Cinética)*
- **Título:** *"Por que você esquece o que ia fazer assim que entra em outro cômodo?"*
- **Por que viraliza:** Identificação imediata ("isso acontece comigo todo dia") + curiosidade científica (Efeito Porta).
- **Gancho (0.0s–2.0s):** `1:1 Hollow Portal` atravessando o recorte de uma porta + texto cinético gigante: `EFEITO PORTA`.
- **Metáfora Física:** Polaroids de memórias sendo varridas da mesa por um `Hand-Follow-Path` quando você cruza o batente.

### Gancho #4 — Dinheiro / História Oculta *(Modelo: #5 Kurzgesagt + #7)*
- **Título:** *"Por que o dinheiro de papel não vale nada — mas todo mundo aceita?"*
- **Por que viraliza:** Pergunta provocativa sobre algo cotidiano + ritmo de documentário investigativo.
- **Gancho (0.0s–2.0s):** Nota rasgada ao meio (`Pixel-Exact Torn-Paper Rip`) + `Stop-Motion Background Swap` com 4 folhas de livro-razão.
- **Metáfora Física:** Ouro na balança vs. carimbo de confiança do banco central.

### Gancho #5 — Mistério / Espaço & Escala *(Modelo: #5 Kurzgesagt + #1 Loop Visual)*
- **Título:** *"O som mais assustador que já gravaram no espaço"*
- **Por que viraliza:** Mistério + áudio/Foley protagonista + retenção até o final para ouvir/ver a revelação.
- **Gancho (0.0s–2.0s):** Onda sonora CRT pulsando em 10fps + texto gigante `SILÊNCIO?`.
- **Metáfora Física:** Sonda espacial em recorte 35mm P&B + espectrograma desenhado à mão (`Hand-Follow-Path`).


---

## 3. Temporada 2 (EP06–EP10) & Lei de Fechamento Dramático

### Lei de Fechamento (Obrigatória em EP06–EP10)
1. **Zero cauda silenciosa:** Alvo de `52–58` palavras por roteiro (`~20.0s–22.5s` de VO). A duração total é travada no múltiplo de `0.30s` imediatamente `1.0s–1.4s` após a última palavra falada.
2. **Clímax em 2ª Pessoa (`s09 -> s10`):** O beat `s09` entrega a virada narrativa falando diretamente com o espectador (`você` / `seu`), e `s10` crava uma tese final dramática sincronizada com a última frase do VO, variando o mecanismo físico de encerramento entre os episódios.

### Gancho #6 — Engenharia / Corte 3D *(Modelo: #8 Animagraffs)*
- **Título:** *"O que acontece dentro de um motor a 6.000 RPM?"* (`ep06-motor`)
- **Fecho (`s10`):** Placa de alerta vermelha em `Heavy Drop` + tremor de 3 quadros → `A CENTÍMETROS DOS SEUS PÉS` / `MILHARES DE EXPLOSÕES POR MINUTO`.

### Gancho #7 — Design / Logos Ocultos *(Modelo: #9 Design + #7 Tipografia Cinética)*
- **Título:** *"O segredo escondido nos logos que você vê todo dia"* (`ep07-marcas`)
- **Fecho (`s10`):** Sublinhado duplo vermelho animado (`Hand-Follow-Path`) → `UMA ORDEM SILENCIOSA` / `SEU CÉREBRO JÁ OBEDECEU`.

### Gancho #8 — Biologia Visceral / Sono *(Modelo: #4 Zack D. Films)*
- **Título:** *"Por que seu corpo paralisa todas as noites?"* (`ep08-sono`)
- **Fecho (`s10`):** Contração dramática de íris/vinheta escura + placa editorial de alto contraste → `PRESO EM SI MESMO` / `ACORDADO SEM PODER MOVER`.

### Gancho #9 — Infraestrutura Oculta & Escala *(Modelo: #5 Kurzgesagt)*
- **Título:** *"A internet não está na nuvem — ela passa no fundo do mar"* (`ep09-cabos`)
- **Fecho (`s10`):** Impacto de carimbo de madeira sobre placa escura (`walnut_stamp`) → `FIOS FRÁGEIS` / `SUSTENTAM TODO O PLANETA`.

### Gancho #10 — Psicologia / Percepção do Tempo *(Modelo: #6 RSA Animate + #7)*
- **Título:** *"Por que o tempo passa mais rápido quando você envelhece?"* (`ep10-tempo`)
- **Fecho (`s10`):** Manifesto impresso com borda dourada e pulso cronológico final → `CRIE DIAS NOVOS` / `OU OS ANOS VÃO SUMIR`.

---

## 4. Temporada 3 (EP11–EP20) — Expansão de Alta Retenção

Todas as leis da Temporada 2 permanecem obrigatórias (`50–58` palavras em VO a `+6%`, zero cauda silenciosa com `1.0s–1.4s` de hold final múltiplo de `0.30s`, virada em 2ª pessoa `s09 -> s10`, mecânicas físicas alternadas em `s10`, portal circular 1:1 e rasgo pixel-exact atrasado).

- **EP11 (`ep11-cafe`):** *O café não te dá energia — ele engana o seu cérebro* (`s10` Heavy Drop Placa Carmim: `CONTA ADIADA / O CANSAÇO VAI COBRAR COM JUROS`)
- **EP12 (`ep12-gps`):** *Sem Einstein, o GPS do seu celular erraria 11 km por dia* (`s10` Sublinhado Duplo `Hand-Follow-Path`: `O TEMPO SE DOBRA / NO SEU BOLSO TODO DIA`)
- **EP13 (`ep13-voz`):** *Por que você odeia ouvir a própria voz em um áudio?* (`s10` Dark Iris Squeeze: `É ASSIM QUE TODOS / OUVEM VOCÊ DE VERDADE`)
- **EP14 (`ep14-supermercado`):** *Por que leite e pão ficam sempre no fundo do supermercado?* (`s10` Carimbo Nogueira: `MAPA PROJETADO / VOCÊ CAMINHOU NA ARMADILHA`)
- **EP15 (`ep15-estrelas`):** *Quando você olha para as estrelas, está vendo fantasmas do passado* (`s10` Manifesto Borda Dourada: `VOCÊ OLHA O CÉU / E ASSISTE AO PASSADO`)
- **EP16 (`ep16-microondas`):** *O micro-ondas não esquenta a comida de dentro para fora* (`s10` Heavy Drop Placa Carmim: `ATRITO INVISÍVEL / BILHÕES DE GIROS POR SEGUNDO`)
- **EP17 (`ep17-inflacao`):** *Por que cem reais hoje compram uma fração do que compravam há 20 anos?* (`s10` Sublinhado Duplo `Hand-Follow-Path`: `DINHEIRO PARADO / DERRETE ENQUANTO VOCÊ DORME`)
- **EP18 (`ep18-coracao`):** *Seu coração faz um trabalho que nenhuma máquina aguenta sem parar* (`s10` Dark Iris Squeeze: `TRÊS BILHÕES DE BATIDAS / PULSANDO EM VOCÊ AGORA`)
- **EP19 (`ep19-vidro`):** *Como areia opaca vira o vidro transparente na palma da sua mão?* (`s10` Carimbo Nogueira: `AREIA CONGELADA / NA PALMA DA SUA MÃO`)
- **EP20 (`ep20-atencao`):** *Você não está distraído por acidente — seu foco foi sequestrado* (`s10` Manifesto Borda Dourada: `SE É GRATUITO / O PREÇO É O SEU TEMPO`)

---

## Padrão Técnico, QA Gates & Encerramentos Dramáticos

- **Formato & Cadência:** `720×1280` (`9:16`), renderizado em `30fps` com trava determinística em passos de 3 quadros (`effective_fps ≈ 10.02 Hz`, `mod3_updates` travado na Fase `2`), scanlines CRT sutis (~`5.33–5.42 px`) via `style_grade.py --look A --phase 1` e verificado em `audit_motion.py`.
- **Narração PT-BR:** `edge-tts` com voz `pt-BR-AntonioNeural --rate="+6%"`, legenda `vo_subs.vtt` sincronizada e mixagem de foley sintético (`synth_foley.py`) para `audio_master.m4a`.
- **3 Portões Obrigatórios (Gates):**
  1. **Gate 1 (Assets & Recortes):** verificação de canal alpha sem halos, peças alinhadas em `4x AA` e jornais/placas `768×1328` sem bordas cortadas.
  2. **Gate 2 (24 Keyframes de Movimento):** conferência de margens seguras, legibilidade PT-BR, tracking mão-caneta, portal `1:1`, carimbo + rasgo de papel pixel-exato (`s05_final_snap.jpg`) e quadro de cortiça com 3 Polaroids + fios vermelhos.
  3. **Gate 3 (Master Final + Seams + Telemetria):** revisão dos 24 quadros renderizados + 4 tiras de costura de corte (`gate3_seams.png`) e aprovação `VERDICT: PASS`.
- **5 Mecânicas Cíclicas de Encerramento (`s10_mode`):**
  1. `heavy_drop` — Placa carmim pesada com impacto de câmera + tese em 2ª pessoa (`EP06`, `EP11`, `EP16`).
  2. `double_underline` — Card escuro com sublinhado duplo em tinta vermelha traçado pela mão com caneta (`EP07`, `EP12`, `EP17`).
  3. `dark_iris` — Íris dramática escura revelando foto em alto contraste + veredito (`EP08`, `EP13`, `EP18`).
  4. `stamp_verdict` — Carimbo 3D em nogueira batendo o selo final em `mix-blend-mode: multiply` (`EP09`, `EP14`, `EP19`).
  5. `gold_manifesto` — Quadro dourado editorial com pulso em vermelho e frase de posicionamento (`EP10`, `EP15`, `EP20`).

---

## Referência do Gerador Temporada 3 (`s3_setup.py`)

```python
#!/usr/bin/env python3
"""Scaffold Season 3 folders (ep11..ep20), write VO scripts, generate VOs, and measure exact durations."""
import math
import subprocess
from pathlib import Path

ROOT = Path(r"C:\Users\AutoMolasFort\.gemini\antigravity\scratch\canal-curiosidades-motion")
PY = str(ROOT / ".venv" / "Scripts" / "python.exe")

EPS = [
    ("ep11-cafe", "EP11 — O café não te dá energia — ele engana o seu cérebro", "Heavy Drop Placa Carmim: CONTA ADIADA / O CANSAÇO VAI COBRAR COM JUROS",
     "O café não cria nenhuma gota de energia no seu corpo. Durante o dia, o cérebro acumula adenosina — a molécula do cansaço. A cafeína apenas tampa esse sensor e esconde a fatura. Você não recarregou a bateria. Só empurrou a exaustão para cobrar com juros daqui a algumas horas."),
    ("ep12-gps", "EP12 — Sem Einstein, o GPS do seu celular erraria 11 km por dia", "Sublinhado Duplo Hand-Follow-Path: O TEMPO SE DOBRA / NO SEU BOLSO TODO DIA",
     "Os satélites do GPS giram vinte mil quilômetros acima de você, onde a gravidade é mais fraca e o tempo corre mais rápido. Sem corrigir a relatividade de Einstein todos os dias, o mapa erraria onze quilômetros. Toda vez que você abre uma rota, seu bolso prova que o tempo se dobra."),
    ("ep13-voz", "EP13 — Por que você odeia ouvir a própria voz em um áudio?", "Dark Iris Squeeze: É ASSIM QUE TODOS / OUVEM VOCÊ DE VERDADE",
     "Quando você fala, sua voz chega aos ouvidos por dois caminhos: pelo ar e vibrando dentro dos ossos do crânio, que deixam tudo mais grave. O gravador capta apenas o som do ar. Aquela voz estranha no áudio não é defeito do microfone — é exatamente como o mundo inteiro ouve você."),
    ("ep14-supermercado", "EP14 — Por que leite e pão ficam sempre no fundo do supermercado?", "Walnut Stamp Slam: MAPA PROJETADO / VOCÊ CAMINHOU NA ARMADILHA",
     "Nada em um supermercado está ali por acaso. Leite, pão e ovos ficam no ponto mais distante da entrada para obrigar você a cruzar corredores inteiros de produtos por impulso. Sem relógios nem janelas para marcar a hora, você entra para comprar um item — e sai carregando o plano de quem desenhou o mapa."),
    ("ep15-estrelas", "EP15 — Quando você olha para as estrelas, está vendo fantasmas do passado", "Manifesto Borda Dourada: VOCÊ OLHA O CÉU / E ASSISTE AO PASSADO",
     "A luz viaja a trezentos mil quilômetros por segundo, mas o espaço é vasto demais. A luz do Sol leva oito minutos até você; a de muitas estrelas viaja há séculos. Algumas já morreram faz tempo. Toda noite em que você olha para o céu, seus olhos assistem a um passado que já acabou."),
    ("ep16-microondas", "EP16 — O micro-ondas não esquenta a comida de dentro para fora", "Heavy Drop Placa Carmim: ATRITO INVISÍVEL / BILHÕES DE GIROS POR SEGUNDO",
     "O micro-ondas não cozinha de dentro para fora. Ele dispara ondas de rádio que fazem as moléculas de água na borda do alimento girarem dois bilhões e meio de vezes por segundo. O atrito gera calor na superfície — e só depois conduz para o centro. Por isso o prato queima sua mão enquanto o meio segue gelado."),
    ("ep17-inflacao", "EP17 — Por que cem reais hoje compram uma fração do que compravam há 20 anos?", "Sublinhado Duplo Hand-Follow-Path: DINHEIRO PARADO / DERRETE ENQUANTO VOCÊ DORME",
     "Uma nota de cem reais continua com o mesmo número impresso no papel, mas perdeu mais de dois terços do seu poder de compra em vinte anos. Quando mais moeda entra em circulação do que bens produzidos, cada nota encolhe em silêncio. Dinheiro parado na gaveta não fica seguro — ele derrete enquanto você dorme."),
    ("ep18-coracao", "EP18 — Seu coração faz um trabalho que nenhuma máquina aguenta sem parar", "Dark Iris Squeeze: TRÊS BILHÕES DE BATIDAS / PULSANDO EM VOCÊ AGORA",
     "Sem tirar um único segundo de férias, seu coração bate cem mil vezes por dia e bombeia mais de sete mil litros de sangue por quase cem mil quilômetros de vasos. Ao longo de uma vida, são quase três bilhões de impulsos. Nenhum motor humano sobrevive décadas sem revisão — exceto o que pulsa no seu peito agora."),
    ("ep19-vidro", "EP19 — Como areia opaca vira o vidro transparente na palma da sua mão?", "Walnut Stamp Slam: AREIA CONGELADA / NA PALMA DA SUA MÃO",
     "A tela na frente dos seus olhos nasceu como areia comum de quartzo. Aquecida a mil e setecentos graus, a areia derrete e perde sua estrutura rígida. Resfriada rápido demais para formar cristais, ela congela em um caos uniforme que deixa a luz atravessar livre. Você toca areia congelada no meio de um salto líquido."),
    ("ep20-atencao", "EP20 — Você não está distraído por acidente — seu foco foi sequestrado", "Manifesto Borda Dourada: SE É GRATUITO / O PREÇO É O SEU TEMPO",
     "Quando você desliza a tela sem saber o que vai aparecer, seu cérebro dispara dopamina pela incerteza — o mesmo gatilho de uma máquina de cassino. A pausa de meio segundo antes do próximo vídeo prende sua atenção mais do que o prêmio. Se o produto é gratuito, o recurso mais caro sendo minerado agora é o seu tempo."),
]


def main():
    for slug, title, closing, vo in EPS:
        ep = ROOT / slug
        for sub in ("assets", "audio", "audit", "compositions", "scripts"):
            (ep / sub).mkdir(parents=True, exist_ok=True)
        (ep / "audio" / "vo_script.txt").write_text(vo, encoding="utf-8")
        (ep / "SCRIPT_AND_BEATS.md").write_text(
            f"# {title}\n**Visual:** Look A (10fps Editorial Archival CRT) | **Formato:** 720x1280 (9:16)\n\n"
            f"## Narração (VO — PT-BR)\n> \"{vo}\"\n\n## Encerramento (`s10`)\n- {closing}\n",
            encoding="utf-8",
        )
        subprocess.run([
            PY, "-m", "edge_tts", "-v", "pt-BR-AntonioNeural", "--rate=+6%",
            "-f", str(ep / "audio" / "vo_script.txt"),
            "--write-media", str(ep / "audio" / "vo_raw.mp3"),
            "--write-subtitles", str(ep / "audio" / "vo_subs.vtt"),
        ], check=True)
        dur = float(subprocess.check_output([
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(ep / "audio" / "vo_raw.mp3")
        ], text=True).strip())
        vtt_lines = [l.strip() for l in (ep / "audio" / "vo_subs.vtt").read_text(encoding="utf-8").splitlines() if "-->" in l]
        last_end = vtt_lines[-1].split("-->")[-1].strip() if vtt_lines else ""
        k = math.ceil((dur + 1.05) / 0.30)
        tot = round(k * 0.30, 2)
        print(f"{slug}: vo={dur:.3f}s (last={last_end}) -> total={tot:.2f}s (hold={tot-dur:.2f}s, {int(round(tot*30))}f)")


if __name__ == "__main__":
    main()
```

---

## Utilitários Compartilhados (`shared_tools/studio_helpers.py`)

```python
#!/usr/bin/env python3
"""Shared studio utilities for Documentary Collage Motion (surfaces, broadsheets, Gate 2/3 sheets)."""
import argparse
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFont


SERIF_BOLD = [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\timesbd.ttf"]
SERIF_REG = [r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\times.ttf"]
MONO = [r"C:\Windows\Fonts\courbd.ttf", r"C:\Windows\Fonts\consolab.ttf"]


def load_font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def make_paper_surface(w: int, h: int, base_rgb: tuple, coarse_amp: float, fine_amp: float, seed: int) -> np.ndarray:
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    coarse = rng.normal(0, 1.0, (max(4, h // 28), max(4, w // 28))).astype(np.float32)
    coarse = cv2.resize(coarse, (w, h), interpolation=cv2.INTER_CUBIC)
    coarse = cv2.GaussianBlur(coarse, (0, 0), 16)
    med = rng.normal(0, 1.0, (max(8, h // 8), max(8, w // 8))).astype(np.float32)
    med = cv2.resize(med, (w, h), interpolation=cv2.INTER_LINEAR)
    fiber = np.repeat(rng.normal(0, 1.0, (1, w)).astype(np.float32), h, axis=0) * 1.4
    fine = rng.normal(0, fine_amp, (h, w)).astype(np.float32)
    delta = coarse * coarse_amp + med * (coarse_amp * 0.45) + fiber + fine
    for c in range(3):
        arr[:, :, c] += delta
    return np.clip(arr, 0, 255).astype(np.uint8)


def cmd_surfaces(args):
    ep = Path(args.ep_dir)
    assets = ep / "assets"
    raw = ep / "raw_assets"
    assets.mkdir(parents=True, exist_ok=True)

    dark = make_paper_surface(720, 1280, (11, 11, 12), 4.2, 2.6, seed=11)
    dark[::80, :] = np.clip(dark[::80, :].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    dark[:, ::80] = np.clip(dark[:, ::80].astype(np.int16) + 7, 0, 255).astype(np.uint8)
    Image.fromarray(dark).save(assets / "bg_dark_paper.jpg", quality=92)

    gray = make_paper_surface(720, 1280, (191, 192, 191), 5.5, 3.0, seed=22)
    Image.fromarray(gray).save(assets / "bg_gray_paper.jpg", quality=92)

    micro = make_paper_surface(720, 1280, (10, 26, 40), 4.0, 2.4, seed=33)
    for y in range(0, 1280, 40):
        step = 18 if y % 160 == 0 else 8
        micro[y, :] = np.clip(micro[y, :].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    for x in range(0, 720, 40):
        step = 18 if x % 160 == 0 else 8
        micro[:, x] = np.clip(micro[:, x].astype(np.int16) + np.array([step // 2, step, step + 6]), 0, 255).astype(np.uint8)
    Image.fromarray(micro).save(assets / "bg_microfilm.jpg", quality=92)

    for bg_name in args.bgs:
        src = raw / bg_name
        if src.exists():
            im = Image.open(src).convert("RGB")
            tw, th = 720, 1280
            scale = max(tw / im.width, th / im.height)
            im = im.resize((int(round(im.width * scale)), int(round(im.height * scale))), Image.LANCZOS)
            lx, ty = (im.width - tw) // 2, (im.height - th) // 2
            im.crop((lx, ty, lx + tw, ty + th)).save(assets / bg_name, quality=92)
    print(f"[studio_helpers] Surfaces ready in {assets}")


def wrap_paragraphs(draw: ImageDraw.ImageDraw, paragraphs: list[str], fnt: ImageFont.ImageFont, max_w: int):
    out = []
    for p in paragraphs:
        words = p.split()
        cur = ""
        for w in words:
            cand = f"{cur} {w}".strip()
            if draw.textlength(cand, font=fnt) <= max_w:
                cur = cand
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
        out.append("")
    return out


def paper_bg(w, h, base_rgb, seed):
    rng = np.random.default_rng(seed)
    arr = np.zeros((h, w, 3), dtype=np.float32)
    arr[:, :] = base_rgb
    low = rng.normal(0, 1.0, (h // 24, w // 24)).astype(np.float32)
    low = cv2.resize(low, (w, h), interpolation=cv2.INTER_CUBIC)
    low = cv2.GaussianBlur(low, (0, 0), 18)
    arr += low[:, :, None] * 9.0
    arr += rng.normal(0, 4.5, (h, w, 1)).astype(np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    dist = np.hypot((xx - w * 0.5) / (w * 0.65), (yy - h * 0.5) / (h * 0.65))
    arr *= np.clip(1.0 - 0.14 * (dist ** 2), 0.80, 1.0)[:, :, None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))


def cmd_broadsheets(args):
    ep = Path(args.ep_dir)
    assets = ep / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(Path(args.config_json).read_text(encoding="utf-8"))

    W, H, M = 768, 1328, 48
    ink, mid, faint, red = (32, 28, 24), (74, 66, 56), (130, 120, 106), (142, 34, 28)
    f_mast = load_font(SERIF_BOLD, 42)
    f_sub = load_font(MONO, 15)
    f_head = load_font(SERIF_BOLD, 24)
    f_body = load_font(SERIF_REG, 16)
    f_mono = load_font(MONO, 16)

    for sheet in cfg["sheets"]:
        idx = int(sheet["idx"])
        bg_rgb = tuple(sheet["bg_rgb"])
        img = paper_bg(W, H, bg_rgb, seed=300 + idx)
        d = ImageDraw.Draw(img)
        d.line((M, 58, W - M, 58), fill=ink, width=4)
        d.line((M, 66, W - M, 66), fill=ink, width=1)
        d.text((W // 2, 98), sheet["masthead"], font=f_mast, fill=ink, anchor="mm")
        d.line((M, 132, W - M, 132), fill=mid, width=2)
        d.text((M, 144), sheet["subhead"], font=f_sub, fill=mid)
        d.text((W - M, 144), sheet.get("year", f"ANO {1964 + idx * 3}"), font=f_sub, fill=mid, anchor="ra")
        d.line((M, 172, W - M, 172), fill=ink, width=2)
        d.text((W // 2, 206), sheet["headline"], font=f_head, fill=red if idx % 2 == 0 else ink, anchor="mm")
        d.line((M, 234, W - M, 234), fill=faint, width=1)

        if sheet["kind"] == "broadsheet":
            col_w = (W - 2 * M - 32) // 2
            x_positions = [M, M + col_w + 32]
            d.line((M + col_w + 16, 248, M + col_w + 16, H - 64), fill=faint, width=1)
            for ci, (cx, paras) in enumerate(zip(x_positions, [sheet["col1"], sheet["col2"]])):
                y = 258
                d.text((cx, y), f"COLUNA 0{ci + 1}", font=f_sub, fill=red if ci == 0 else mid)
                y += 28
                d.line((cx, y, cx + col_w, y), fill=mid, width=1)
                y += 18
                for ln in wrap_paragraphs(d, paras, f_body, col_w - 4):
                    if y > H - 78:
                        break
                    if ln == "":
                        y += 10
                    else:
                        d.text((cx, y), ln, font=f_body, fill=ink)
                        y += 24
        else:
            y = 264
            for r_i, row in enumerate(sheet["rows"]):
                if y > H - 72:
                    break
                d.line((M, y + 32, W - M, y + 32), fill=red if r_i % 5 == 0 else faint, width=1)
                d.text((M + 8, y), row[0], font=f_mono, fill=ink)
                d.text((W - M - 140, y), row[1], font=f_mono, fill=mid, anchor="ra")
                d.text((W - M - 8, y), row[2], font=f_mono, fill=red, anchor="ra")
                y += 46

        ImageEnhance.Contrast(img).enhance(0.88).save(assets / f"tex_news_swap_{idx}.jpg", quality=92)
    print(f"[studio_helpers] Built 4 broadsheets/ledgers in {assets}")


def cmd_tile_gate2(args):
    ep = Path(args.ep_dir)
    files = sorted((ep / "audit" / "gate2_frames").glob("*.png"))
    if not files:
        raise FileNotFoundError("No PNG snapshots found in audit/gate2_frames")
    cols, rows = 6, (len(files) + 5) // 6
    tw, th, pad_top = 270, 480, 34
    sheet = Image.new("RGB", (cols * tw, rows * (th + pad_top)), (16, 16, 18))
    draw = ImageDraw.Draw(sheet)
    fnt = load_font(MONO, 17)
    for i, fp in enumerate(files):
        r, c = divmod(i, cols)
        x, y = c * tw, r * (th + pad_top)
        im = Image.open(fp).convert("RGB").resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        sheet.paste(im, (x + 3, y + pad_top))
        draw.text((x + 8, y + 6), f"#{i + 1:02d} {fp.stem}", font=fnt, fill=(242, 238, 224))
    out_p = ep / "audit" / "gate2_sheet.png"
    sheet.save(out_p, quality=92)
    print(f"[studio_helpers] Tiled {len(files)} frames -> {out_p}")


def cmd_extract_gate3(args):
    ep = Path(args.ep_dir)
    vid = ep / "out_master.mp4"
    cap = cv2.VideoCapture(str(vid))
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open {vid}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    fnt = load_font(MONO, 17)

    cfg = json.loads(Path(args.config_json).read_text(encoding="utf-8"))
    stamps = cfg["stamps_24"]
    seams = cfg["seams"]

    tw, th, pad_top = 270, 480, 34
    s24 = Image.new("RGB", (6 * tw, 4 * (th + pad_top)), (16, 16, 18))
    d24 = ImageDraw.Draw(s24)
    for i, t in enumerate(stamps[:24]):
        idx = min(total - 1, int(round(t * fps)))
        cap.set(cv2.CAP_PROP_POS_FRAMES, max(0, idx))
        ok, fr = cap.read()
        if not ok:
            continue
        r, c = divmod(i, 6)
        x, y = c * tw, r * (th + pad_top)
        im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((tw - 6, th - 6), Image.Resampling.LANCZOS)
        s24.paste(im, (x + 3, y + pad_top))
        d24.text((x + 8, y + 6), f"#{i + 1:02d} t={t:.2f}s (F{idx + 1})", font=fnt, fill=(242, 238, 224))
    s24.save(ep / "audit" / "gate3_sheet.png", quality=92)

    sw, sh, spad = 260, 462, 36
    sseam = Image.new("RGB", (4 * sw, len(seams) * (sh + spad)), (14, 14, 16))
    dseam = ImageDraw.Draw(sseam)
    for row_i, (label, cut_t) in enumerate(seams):
        cut_idx = int(round(cut_t * fps))
        active_cut = cut_idx + ((2 - (cut_idx % 3)) % 3)
        ticks = [active_cut - 6, active_cut - 3, active_cut, active_cut + 3]
        y0 = row_i * (sh + spad)
        dseam.text((10, y0 + 6), f"{label} (cut @ {cut_t:.2f}s)", font=fnt, fill=(245, 225, 110))
        for ci, fi in enumerate(ticks):
            fi = max(0, min(total - 1, fi))
            cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
            ok, fr = cap.read()
            if not ok:
                continue
            im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)).resize((sw - 6, sh - 6), Image.Resampling.LANCZOS)
            sseam.paste(im, (ci * sw + 3, y0 + spad))
            dseam.text((ci * sw + 10, y0 + spad + 6), f"F{fi + 1} ({fi / fps:.2f}s)", font=fnt, fill=(255, 255, 255))
    sseam.save(ep / "audit" / "gate3_seams.png", quality=92)
    cap.release()
    print(f"[studio_helpers] Saved gate3_sheet.png and gate3_seams.png in {ep / 'audit'}")


def main():
    p = argparse.ArgumentParser()
    sub = p.add_subparsers(dest="cmd", required=True)
    sp1 = sub.add_parser("surfaces")
    sp1.add_argument("ep_dir")
    sp1.add_argument("--bgs", nargs="*", default=[])
    sp1.set_defaults(func=cmd_surfaces)

    sp2 = sub.add_parser("broadsheets")
    sp2.add_argument("ep_dir")
    sp2.add_argument("config_json")
    sp2.set_defaults(func=cmd_broadsheets)

    sp3 = sub.add_parser("tile-gate2")
    sp3.add_argument("ep_dir")
    sp3.set_defaults(func=cmd_tile_gate2)

    sp4 = sub.add_parser("extract-gate3")
    sp4.add_argument("ep_dir")
    sp4.add_argument("config_json")
    sp4.set_defaults(func=cmd_extract_gate3)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
```

---

## Resumo do Orquestrador HTML/GSAP (`s3_builder.py`)

- **Estrutura de 10 composições por episódio (`s01`–`s10`):** hook visual escuro com recorte (`s01`), gráfico traçado à mão (`s02`), troca de jornais arquivísticos (`s03`), portal circular `4x AA` (`s04`), ficha/ledger carimbada (`s05`), rasgo vertical revelando textura macro (`s06`), quadro de cortiça com 1ª Polaroid (`s07`), cena full-bleed com placa inferior (`s08`), quadro investigativo com 3 Polaroids e fios pin-to-pin (`s09`) e fechamento dramático rotacionado (`s10`).
- **Invariantes implementadas em `s3_builder.py`:** `hold1` calibrado (`durs[0] - 0.62`) para evitar tweens GSAP sobrepostos, rampa de opacidade limpa do título no portal, sincronização exata dos pinos e fios em `s09` (`y12` `0.36..0.52`, `p3` `0.54`) e `strokeDashoffset` direto via GSAP nos traços de sublinhado.
