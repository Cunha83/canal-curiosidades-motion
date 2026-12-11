# Canal de Curiosidades & Variedades — Documentary Collage Motion

Canal de curiosidades e variedades em vídeos verticais **9:16** (`720×1280`), em Português (`PT-BR`), estilizados em **Look A (10fps Editorial Archival CRT)** com scanlines, granulação de arquivo e mixagem de foley + narração neural (`pt-BR-AntonioNeural`).

## Estrutura do Projeto

- [`BLUEPRINT.md`](BLUEPRINT.md): Regras visuais, diretrizes Look A, cadência `mod3`, e padrões de roteiro e encerramento das Temporadas 1, 2 e 3.
- `docs/notebooklm/`: 5 fontes consolidadas em Markdown contendo a conversa completa, arquitetura, roteiros, VOs, legendas e telemetria das Temporadas 1–3.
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

### Temporada 3 (Escala Completa — 10 Episódios)
11. `ep11-cafe/` — O café não te dá energia — ele engana o seu cérebro
12. `ep12-gps/` — Sem Einstein, o GPS do seu celular erraria 11 km por dia
13. `ep13-voz/` — Por que sua voz parece estranha no áudio do celular
14. `ep14-supermercado/` — Nada em um supermercado está ali por acaso
15. `ep15-estrelas/` — Quando você olha para uma estrela, você está olhando para o passado
16. `ep16-microondas/` — O micro-ondas não cozinha de dentro para fora
17. `ep17-inflacao/` — A nota de R$ 100 não mudou, quem encolheu foi o que ela compra
18. `ep18-coracao/` — Seu coração bate 100 mil vezes por dia sem tirar um segundo de férias
19. `ep19-vidro/` — O vidro que você toca todos os dias é areia congelada no caos
20. `ep20-atencao/` — Por que deslizar a tela vicia igual a uma máquina de cassino

Cada pasta de episódio contém `SCRIPT_AND_BEATS.md`, `beats_timing.json`, composições HTML/GSAP (`index.html` + `compositions/s01..s10.html`), ativos gráficos (`assets/`), faixas de áudio (`audio/`), relatórios de auditoria visual (`audit/gate1_sheet.png`, `gate2_sheet.png`, `gate3_sheet.png`, `gate3_seams.png`) e a entrega master renderizada (`out_master.mp4`).
