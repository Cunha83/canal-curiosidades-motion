# Ovelhinha Lili — O Nascimento de Jesus (Natal) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produzir o vídeo longo infantil cristão em `pt-BR` (*"O Nascimento de Jesus — História de Natal para Crianças | Ovelhinha Lili"*, 16:9, 6–10 min), a Thumbnail (`1280x720`) e 2 Shorts (`9:16`, ≤ 40s), com consistência visual estrita da Ovelhinha Lili.

**Architecture:** Pipeline determinístico em `ovelhinha-lili-natal/` dividido em: (1) geração de áudio neural feminino suave `pt-BR` (`edge-tts`) + instrumental natalino suave (`48kHz`) mixado a `-26 dB`; (2) geração de keyframes 2D consistentes via Nano Banana (`image-generator`) ancorados nas 3 imagens de referência oficiais; (3) renderização FFmpeg (`1920x1080` e `1080x1920` a 30fps) com movimento suave, partículas de luz/neve e transições cross-dissolve.

**Tech Stack:** Python 3.11, `edge-tts`, `numpy`, `scipy`, `pillow`, `FFmpeg 9.0`, `image-generator` (Nano Banana).

**Spec:** `docs/superpowers/specs/2026-12-17-ovelhinha-lili-natal-design.md`

## Global Constraints
- Narração 100% literal, cena a cena (Cenas 1–12), sem alterar nenhuma palavra.
- Consistência absoluta da Ovelhinha Lili: ovelhinha branca fofa, lã cacheada volumosa, rosto bege claro, olhos grandes castanhos com cílios, bochechas rosadas, lacinho amarelo no topo da cabeça, patinhas curtas (idêntica às 3 referências).
- Zero texto, letras ou legendas queimadas nas cenas do vídeo longo e nos 2 Shorts.
- Único texto permitido: `"JESUS NASCEU!"` na Thumbnail (`1280x720`), em letras amarelas grandes arredondadas com contorno escuro na parte inferior.
- Duração vídeo longo: `360s–600s` (6–10 min). Duração Shorts 1 e 2: `≤ 40.0s`.

---

### Task 1: Estrutura do Projeto, Referências e Roteiro JSON
- [ ] **Step 1:** Copiar as 3 imagens de referência oficiais para `ovelhinha-lili-natal/references/` (`ref_sheet.jpg`, `ref_closeup.jpg`, `ref_banner.jpg`).
- [ ] **Step 2:** Criar `ovelhinha-lili-natal/script_scenes.json` com as 12 cenas, textos exatos da narração e metadados de keyframes.

### Task 2: Pipeline de Áudio (`generate_audio.py`)
- [ ] **Step 1:** Criar `ovelhinha-lili-natal/generate_audio.py` para gerar a narração `pt-BR` feminina suave (`pt-BR-FranciscaNeural`, `rate="-12%"`) das 12 cenas, além da narração ajustada do Short 1 (Cenas 6+7 em `≤ 40s`) e Short 2 (Cena 5 em `≤ 40s`).
- [ ] **Step 2:** Sintetizar trilha instrumental natalina suave em WAV (`48kHz` estéreo, timbre de caixinha de música / harpa / cordas quentes em andamento calmo) em `ovelhinha-lili-natal/audio/music_christmas_soft.wav`.
- [ ] **Step 3:** Executar `generate_audio.py`, validar durações individuais de cada cena e confirmar que a soma com pausas contemplativas (`3.0s–4.0s`) fica entre `360s` e `600s`, e Shorts `≤ 40s`.

### Task 3: Geração e Auditoria de Imagens via Nano Banana (`image-generator`)
- [ ] **Step 1:** Gerar imagens `16:9` das Cenas 1–6 (incluindo variações `3a/3b`, `4a/4b`) via `image-generator` usando as referências oficiais da Lili.
- [ ] **Step 2:** Gerar imagens `16:9` das Cenas 7–12 (incluindo variações `9a/9b`, `12a/12b`) via `image-generator` usando as referências oficiais da Lili.
- [ ] **Step 3:** Gerar Thumbnail (`1280x720` com `"JESUS NASCEU!"`) e imagens `9:16` dedicadas para Short 1 (Cenas 6 e 7) e Short 2 (Cena 5).
- [ ] **Step 4:** Inspecionar visualmente todas as imagens geradas (consistência da Lili, ausência de texto nas cenas, legibilidade da Thumbnail) e regenerar qualquer imagem com desvio.

### Task 4: Renderização e Mixagem (`build_video.py`)
- [ ] **Step 1:** Criar `ovelhinha-lili-natal/build_video.py` para animar cada keyframe com zoom/pan suave, overlays sutis de brilho/neve, transições `xfade`, mixagem da trilha a `-26 dB` e normalização LUFS.
- [ ] **Step 2:** Renderizar `O_Nascimento_de_Jesus_Ovelhinha_Lili_16x9.mp4` (`1920x1080`), `short1_anjos_pastores_9x16.mp4` (`1080x1920`), `short2_manjedoura_9x16.mp4` (`1080x1920`) e `thumbnail_1280x720.png`.

### Task 5: Verificação Final (QA)
- [ ] **Step 1:** Verificar via `ffprobe` resolução, fps, codec, duração exata de cada MP4 (`360–600s` longo, `≤ 40s` Shorts) e dimensões da Thumbnail (`1280x720`).
- [ ] **Step 2:** Extrair contact sheet dos vídeos renderizados para confirmar ausência de artefatos e entregar os 4 arquivos finais ao usuário.
