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
