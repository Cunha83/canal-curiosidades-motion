#!/usr/bin/env python3
"""Generate authentic full-bleed Portuguese broadsheet/ledger swaps with proper wrapping and unique rows."""
from pathlib import Path
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageEnhance


SERIF_BOLD = [r"C:\Windows\Fonts\georgiab.ttf", r"C:\Windows\Fonts\timesbd.ttf"]
SERIF_REG = [r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\times.ttf"]
MONO = [r"C:\Windows\Fonts\courbd.ttf", r"C:\Windows\Fonts\consolab.ttf"]


def font(paths, size):
    for p in paths:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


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
        out.append("")  # paragraph spacing
    return out


def build_broadsheets(assets_dir: Path):
    W, H = 768, 1328
    M = 48
    ink = (32, 28, 24)
    mid = (74, 66, 56)
    faint = (130, 120, 106)
    red = (142, 34, 28)

    col1_a = [
        "Estudos clínicos confirmam que estímulos súbitos ativam o núcleo amigdaliano em poucos milissegundos.",
        "Antes que o córtex pré-frontal organize uma análise lógica, a rota talâmica direta dispara sinais de alerta.",
        "Medições laboratoriais revelam suspensão temporária de tarefas cognitivas complexas diante de ruídos intensos.",
        "O organismo prioriza sobrevivência imediata, redirecionando fluxo sanguíneo para grandes grupos musculares.",
        "Pesquisadores registram dilatação pupilar mensurável logo após a descarga inicial de catecolaminas.",
        "A resposta autonômica persiste por vários segundos mesmo quando a fonte do susto já foi identificada.",
    ]
    col2_a = [
        "O eixo hipotálamo-hipófise coordena a liberação rápida de adrenalina e noradrenalina na corrente sanguínea.",
        "Com mais luz atingindo a retina, o campo visual periférico amplia a detecção de movimentos inesperados.",
        "Simultaneamente, o ritmo cardíaco acelera até dobrar a frequência de repouso em menos de meio segundo.",
        "Registros eletroencefalográficos mostram que a percepção consciente chega depois do reflexo motor inicial.",
        "Esse atraso evolutivo garantiu vantagem decisiva em ambientes hostis muito antes da linguagem humana.",
        "Após a avaliação racional do contexto, o sistema parassimpático inicia a desaceleração gradual do pulso.",
    ]
    col1_b = [
        "Quando um sinal visual inesperado atinge o tálamo, duas rotas neurais divergem dentro do encéfalo.",
        "A via rápida alcança a amígdala cerebral sem aguardar a verificação detalhada do neocórtex.",
        "Hormônios do estresse agudo elevam a pressão arterial e aumentam a disponibilidade imediata de glicose.",
        "A respiração torna-se curta e superficial para oxigenar rapidamente os tecidos em estado de prontidão.",
        "Testes de latência mostram que o piscar defensivo ocorre muito antes da formulação de qualquer palavra.",
        "Cada episódio ativa memórias emocionais antigas associadas a padrões semelhantes de perigo.",
    ]
    col2_b = [
        "Instrumentos ópticos registram midríase rápida com ganho expressivo de sensibilidade em baixa luminosidade.",
        "A vasoconstrição periférica explica a sensação súbita de frio nas mãos durante um susto intenso.",
        "Enquanto o alarme permanece ativo, a atenção se estreita exclusivamente para o estímulo ameaçador.",
        "Somente após quinhentos milissegundos o hipocampo e o lobo frontal integram o cenário completo.",
        "Caso não haja risco real, circuitos inibitórios reduzem gradualmente o disparo elétrico da amígdala.",
        "O arquivo experimental documenta dezenas de casos com assinatura fisiológica praticamente idêntica.",
    ]

    ledger_a = [
        ("01 · Latência Talâmica", "0,04 s", "INICIAL"),
        ("02 · Disparo Amigdaliano", "0,08 s", "CRÍTICO"),
        ("03 · Inibição Pré-Frontal", "0,14 s", "ATIVO"),
        ("04 · Reflexo Motor Cervical", "0,19 s", "RÁPIDO"),
        ("05 · Descarga Simpática", "0,24 s", "ELEVADO"),
        ("06 · Liberação Adrenalina", "0,31 s", "+240%"),
        ("07 · Pico Noradrenalina", "0,35 s", "+185%"),
        ("08 · Abertura Palpebral", "0,38 s", "AMPLA"),
        ("09 · Midríase Pupilar", "0,42 s", "+38%"),
        ("10 · Ganho de Luminosidade", "0,44 s", "MÁXIMO"),
        ("11 · Taquicardia Súbita", "0,48 s", "2,0×"),
        ("12 · Pressão Sistólica", "0,52 s", "+34 mm"),
        ("13 · Vasoconstrição Cutânea", "0,58 s", "FORTE"),
        ("14 · Fluxo Muscular", "0,64 s", "+160%"),
        ("15 · Liberação de Glicose", "0,72 s", "ALTA"),
        ("16 · Frequência Respiratória", "0,80 s", "+65%"),
        ("17 · Tensão Postural", "0,88 s", "PRONTO"),
        ("18 · Varredura Visual", "0,95 s", "FOCADA"),
        ("19 · Avaliação Contextual", "1,20 s", "TARDIA"),
        ("20 · Freio Vagal Inicial", "1,85 s", "ESTÁVEL"),
        ("21 · Retorno Cortical", "2,40 s", "NORMAL"),
    ]
    ledger_b = [
        ("01 · Impacto Acústico", "0,03 s", "DETECT"),
        ("02 · Filtro Talâmico", "0,07 s", "DIRETO"),
        ("03 · Alarme Químico", "0,12 s", "DISPARO"),
        ("04 · Bloqueio Lógico", "0,18 s", "OFF"),
        ("05 · Sinal Autonômico", "0,25 s", "ALTO"),
        ("06 · Pulso Adrenérgico", "0,32 s", "+220%"),
        ("07 · Dilatação da Íris", "0,39 s", "+41%"),
        ("08 · Captação de Luz", "0,43 s", "AMPLIA"),
        ("09 · Batimento Cardíaco", "0,49 s", "2,1×"),
        ("10 · Débito Sanguíneo", "0,55 s", "PICO"),
        ("11 · Resposta Galvânica", "0,61 s", "+95%"),
        ("12 · Alerta Muscular", "0,68 s", "TENSO"),
        ("13 · Estreitamento Foco", "0,76 s", "TÚNEL"),
        ("14 · Supressão Digestiva", "0,84 s", "PAUSA"),
        ("15 · Oxigenação Rápida", "0,92 s", "+58%"),
        ("16 · Reconhecimento Facial", "1,05 s", "PARCIAL"),
        ("17 · Checagem Memória", "1,18 s", "ATIVA"),
        ("18 · Leitura Espacial", "1,35 s", "CLARA"),
        ("19 · Reavaliação Risco", "1,60 s", "BAIXO"),
        ("20 · Regulação Parassimp.", "2,05 s", "INICIA"),
        ("21 · Equilíbrio Basal", "2,65 s", "RECUP"),
    ]

    f_mast = font(SERIF_BOLD, 42)
    f_sub = font(MONO, 15)
    f_head = font(SERIF_BOLD, 24)
    f_body = font(SERIF_REG, 16)
    f_mono = font(MONO, 16)

    specs = [
        (1, (226, 218, 200), "GAZETA NEURAL", "EDIÇÃO DE ARQUIVO · N.º 1402", "broadsheet",
         "SINAPSE DE ALERTA DISPARA ANTES DA RAZÃO", (col1_a, col2_a)),
        (2, (214, 206, 188), "REGISTRO CLÍNICO", "BOLETIM DE FISIOLOGIA · FOLHA 27", "ledger",
         "TABELA DE RESPOSTA AUTONÔMICA", ledger_a),
        (3, (230, 224, 212), "DIÁRIO CIENTÍFICO", "CADERNO DE NEUROLOGIA · SÉRIE B", "broadsheet",
         "CIRCUITO DO MEDO ASSUME O CONTROLE", (col1_b, col2_b)),
        (4, (208, 200, 184), "DOSSIÊ AMÍGDALA", "ARQUIVO EXPERIMENTAL · VOL. IX", "ledger",
         "PROTOCOLO DE SOBREVIVÊNCIA", ledger_b),
    ]

    for idx, bg_rgb, mast, sub, kind, headline, payload in specs:
        img = paper_bg(W, H, bg_rgb, seed=200 + idx)
        d = ImageDraw.Draw(img)
        d.line((M, 58, W - M, 58), fill=ink, width=4)
        d.line((M, 66, W - M, 66), fill=ink, width=1)
        d.text((W // 2, 98), mast, font=f_mast, fill=ink, anchor="mm")
        d.line((M, 132, W - M, 132), fill=mid, width=2)
        d.text((M, 144), sub, font=f_sub, fill=mid)
        d.text((W - M, 144), f"ANO {1964 + idx * 3}", font=f_sub, fill=mid, anchor="ra")
        d.line((M, 172, W - M, 172), fill=ink, width=2)
        d.text((W // 2, 206), headline, font=f_head, fill=red if idx % 2 == 0 else ink, anchor="mm")
        d.line((M, 234, W - M, 234), fill=faint, width=1)

        if kind == "broadsheet":
            col_w = (W - 2 * M - 32) // 2
            x_positions = [M, M + col_w + 32]
            d.line((M + col_w + 16, 248, M + col_w + 16, H - 64), fill=faint, width=1)
            for ci, (cx, paras) in enumerate(zip(x_positions, payload)):
                y = 258
                d.text((cx, y), f"COLUNA 0{ci + 1}", font=f_sub, fill=red if ci == 0 else mid)
                y += 28
                d.line((cx, y, cx + col_w, y), fill=mid, width=1)
                y += 18
                lines = wrap_paragraphs(d, paras, f_body, col_w - 4)
                for ln in lines:
                    if y > H - 78:
                        break
                    if ln == "":
                        y += 10
                    else:
                        d.text((cx, y), ln, font=f_body, fill=ink)
                        y += 24
        else:
            y = 264
            for r_i, row in enumerate(payload):
                if y > H - 72:
                    break
                d.line((M, y + 32, W - M, y + 32), fill=red if r_i % 5 == 0 else faint, width=1)
                d.text((M + 8, y), row[0], font=f_mono, fill=ink)
                d.text((W - M - 140, y), row[1], font=f_mono, fill=mid, anchor="ra")
                d.text((W - M - 8, y), row[2], font=f_mono, fill=red, anchor="ra")
                y += 46

        out = ImageEnhance.Contrast(img).enhance(0.88)
        out.save(assets_dir / f"tex_news_swap_{idx}.jpg", quality=92)
    print("[fix_gate1] Rebuilt 4 wrapped/unique Portuguese broadsheets & ledgers.")


def main():
    root = Path(__file__).resolve().parent.parent
    assets = root / "assets"
    skill = Path(r"C:\Users\AutoMolasFort\.gemini\config\skills\documentary-collage-motion")
    py = sys.executable

    build_broadsheets(assets)

    subprocess.run([
        py, str(skill / "scripts" / "tactile_studio.py"), "gate1-sheet",
        str(root / "audit" / "gate1_sheet.png"),
        str(assets / "brass_weight.png"),
        str(assets / "walnut_stamp.png"),
        str(assets / "hand_pen.png"),
        str(assets / "heart_anatomy.png"),
        str(assets / "polaroid_xray.png"),
        str(assets / "polaroid_shock.png"),
        str(assets / "polaroid_brain.png"),
        str(assets / "tex_news_swap_1.jpg"),
        str(assets / "tex_news_swap_2.jpg"),
    ], check=True)


if __name__ == "__main__":
    main()
