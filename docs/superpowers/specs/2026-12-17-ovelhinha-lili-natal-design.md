# Design Spec: O Nascimento de Jesus — História de Natal para Crianças | Ovelhinha Ruth

**Data:** 2026-12-17  
**Nota v1.1:** Personagem renomeada de *Ovelhinha Lili* para **Ovelhinha Ruth** (mantendo 100% o mesmo visual das referências oficiais e entregáveis renomeados para `O_Nascimento_de_Jesus_Ovelhinha_Ruth_16x9.mp4`).  
**Abordagem selecionada:** Abordagem A — Keyframes Consistentes (Nano Banana / `image-generator`) + Animação 2D Suave (FFmpeg) + Narração Neural Feminina `pt-BR` + Instrumental Natalino Suave  
**Público-alvo:** Crianças de 3 a 7 anos (linguagem simples, ritmo calmo, tom acolhedor)

---

## 1. Entregáveis e Especificações Técnicas

| Entregável | Arquivo de Saída (`ovelhinha-lili-natal/`) | Resolução / Aspecto | Duração Alvo | Áudio |
| :--- | :--- | :--- | :--- | :--- |
| **Vídeo Longo** | `O_Nascimento_de_Jesus_Ovelhinha_Lili_16x9.mp4` | `1920x1080` (16:9, 30fps, H.264) | **6 a 10 minutos** (~6m30s–7m30s) | Narração feminina suave `pt-BR` + instrumental natalino bem baixinho (`-26 dB` relativo à voz) |
| **Thumbnail** | `thumbnail_1280x720.png` | `1280x720` (16:9) | Estática | N/A |
| **Short 1** | `short1_anjos_pastores_9x16.mp4` | `1080x1920` (9:16, 30fps, H.264) | **≤ 40s** (~38–39s) | Mesma narração exata das Cenas 6 + 7 (ritmo ajustado para caber em ≤ 40s) + instrumental suave |
| **Short 2** | `short2_manjedoura_9x16.mp4` | `1080x1920` (9:16, 30fps, H.264) | **≤ 40s** (~33–36s) | Mesma narração exata da Cena 5 + instrumental suave |

---

## 2. Regra de Consistência Visual (Obrigatória)

- **Referências oficiais:** As 3 imagens enviadas pelo usuário são copiadas para `ovelhinha-lili-natal/references/`:
  - `ref_sheet.jpg` (folha de poses/expressões da Ovelhinha Lili)
  - `ref_closeup.jpg` (close frontal)
  - `ref_banner.jpg` (Lili em cenário 2D)
- **Ficha fixa da Ovelhinha Lili:**
  - Ovelhinha branca fofa, lã cacheada volumosa, rosto bege claro, olhos grandes castanhos com cílios, bochechas rosadas, lacinho amarelo no topo da cabeça, patinhas curtas.
  - Estilo: animação 2D infantil fofa, cores vivas, traço arredondado, luz suave.
- **Restrição absoluta de texto:**
  - **Zero texto, letras, números ou legendas queimadas** em todas as 12 cenas do vídeo longo e nos 2 Shorts.
  - **Único texto permitido:** `"JESUS NASCEU!"` na Thumbnail (`1280x720`), em letras amarelas grandes e arredondadas com contorno escuro na parte inferior.
- **Personagens bíblicos:** Maria, José, anjo Gabriel, anjos, pastores e três magos mantêm estilo 2D fofo, traço arredondado, roupas bíblicas consistentes entre todas as cenas.

---

## 3. Estrutura de Cenas e Keyframes

Para manter engajamento calmo sem aparência de "slide estático" durante 6–10 minutos, cenas com mudança de ação ou clímax possuem **2 keyframes** (sub-cenas `a` e `b`), gerados com Nano Banana usando `ref_sheet.jpg` + `ref_closeup.jpg`:

1. **Cena 1 — Abertura:** Lili de frente, sorrindo e acenando a patinha, campinho verde ao entardecer, estrela grande brilhante no céu.
2. **Cena 2 — Maria e o anjo:** Maria jovem de vestido azul e véu claro, mãos no peito, surpresa e alegre; anjo Gabriel ao lado com asas brancas e luz dourada suave; Lili escondidinha atrás de uma plantinha olhando encantada.
3. **Cena 3 — Viagem para Belém:** Estrada de terra entre colinas ao pôr do sol; Maria sobre burrinho cinza bonzinho, José ao lado segurando a rédea; Lili trotando atrás com trouxinha nas costas. *(2 variações: plano amplo da viagem + detalhe acolhedor caminhando)*
4. **Cena 4 — Sem lugar na hospedaria:** Rua de Belém à noite, casinhas de pedra com janelas acesas; José batendo numa porta, Maria cansada; Lili sentadinha na calçada preocupada. *(2 variações: batendo à porta + senhor bondoso apontando o estábulo)*
5. **Cena 5 — Jesus na manjedoura:** Interior aconchegante do estábulo, luz quente de lamparina; Maria e José sorrindo para o bebê Jesus na manjedoura com palha dourada; boi e burrinho com carinho; Lili deitadinha ao lado, olhinhos brilhando. *(+ versão 9:16 dedicada para Short 2)*
6. **Cena 6 — Anjo e pastores:** Campo escuro sob céu estrelado; pastores com cajados olhando para cima surpresos; anjo cercado de luz dourada; ovelhinhas brancas e Lili no meio, boquinha aberta de espanto. *(+ versão 9:16 dedicada para Short 1)*
7. **Cena 7 — Anjos cantando:** Céu noturno cheio de anjos cantando, estrelas brilhando, luz dourada descendo; pastores e ovelhinhas olhando para cima; Lili de olhinhos fechados sorrindo. *(+ versão 9:16 dedicada para Short 1)*
8. **Cena 8 — Pastores visitam Jesus:** Pastores ajoelhados diante da manjedoura sorrindo; Maria segurando o bebê; Lili ao lado com patinhas juntas em oração.
9. **Cena 9 — Estrela e magos:** *(2 keyframes)* `9a`: três magos com roupas coloridas e camelos seguindo estrela enorme brilhante; `9b`: ajoelhados oferecendo ouro, incenso e mirra diante de Maria com Jesus um pouquinho maior, Lili sentadinha perto dos camelos encantada.
10. **Cena 10 — Significado do Natal:** Lili de frente sorrindo, guirlanda de Natal ao fundo, luzinhas coloridas, neve suave caindo.
11. **Cena 11 — Versículo:** Lili segurando livrinho azul aberto, estrela dourada brilhando acima dela, sem nenhum texto na imagem.
12. **Cena 12 — Oração e despedida:** *(2 keyframes)* `12a`: Lili de olhinhos fechados, patinhas juntas em oração, céu estrelado com estrela de Belém; `12b`: abre os olhos, acena e manda um beijo (seguido de fade suave para preto).

---

## 4. Pipeline de Áudio e Pacing (6–10 minutos)

- **Narração (`edge-tts`):** Voz feminina `pt-BR-FranciscaNeural` (ou `pt-BR-ThalitaMultilingualNeural` após teste rápido de suavidade), gerada cena a cena com o texto **100% literal** do roteiro.
- **Pacing do Vídeo Longo:**
  - Velocidade calma (`rate="-12%"`) para fala acolhedora infantil (~5m40s–6m00s de fala).
  - Abertura instrumental suave (`4.0s`) antes da Cena 1 + pausas contemplativas (`2.5s–3.5s`) entre as cenas + encerramento suave pós-Cena 12 (`5.0s` + fade out), totalizando **~6m30s–7m15s** (dentro da faixa de 6 a 10 minutos).
- **Trilha Instrumental Natalina:**
  - Melodia instrumental natalina suave (timbre de caixinha de música / harpa / pad quente em tom maior calmo, sem percussão pesada) sintetizada de forma limpa em WAV (`48kHz`) ou gerada e mixada a **`-26 dB` abaixo da narração**, com compressão/ducking suave e normalização final (`-16 LUFS` para YouTube longo, `-14 LUFS` para Shorts).
- **Pacing dos Shorts:**
  - **Short 1 (Cenas 6 + 7):** Texto exato das Cenas 6 e 7, com `rate` ajustado (ex. `+18%` a `+22%`, mantendo naturalidade e doçura) e transições enxutas para fechar em **≤ 40.0s**.
  - **Short 2 (Cena 5):** Texto exato da Cena 5 em ritmo calmo natural (~33–36s, já **≤ 40.0s**).

---

## 5. Animação 2D Suave e Renderização (`FFmpeg`)

- Cada keyframe é renderizado em `30fps` com:
  - Movimento de câmera contínuo ultra-suave (`zoompan` lento de 1.00→1.06 ou pan horizontal sutil em 60fps/30fps sem tremor).
  - Overlays procedurais suaves (neve caindo na Cena 10, brilho estelar/pó dourado suave nas cenas noturnas/celestiais).
  - Transições `xfade` (cross-dissolve suave de `0.8s–1.0s`) entre cenas e `fade=out` no final da Cena 12.
- **Verificação visual obrigatória:** Extração de frames de contato (contact sheet) de todas as 12 cenas, dos 2 Shorts e da Thumbnail para inspeção visual rigorosa da consistência da Lili e ausência de texto nas cenas.
