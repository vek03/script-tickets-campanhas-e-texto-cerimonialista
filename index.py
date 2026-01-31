from PIL import Image, ImageDraw, ImageFont
import os

# =========================
# CONFIGURAÇÕES
# =========================

ITEM_NOME = "Refrigerante + Mini Pizza"
VALOR = "R$ 3,00"

COR_FUNDO = (227, 242, 253)
COR_TEXTO = (0, 0, 0)

LOGO_PATH = "garras.jpeg"

OUTPUT_DIR = "outputs"
OUTPUT_PDF = os.path.join(OUTPUT_DIR, "31_01_2026-refrigerante.pdf")

TICKETS_POR_LINHA = 3
TICKETS_POR_COLUNA = 6
MARGEM = 45

ESPACO_ENTRE_NOME_E_VALOR = 40  # <<< CONTROLA O ESPAÇO ENTRE OS TEXTOS

FONTE_TITULO = "arial.ttf"
FONTE_VALOR = "arial.ttf"

# =========================
# A4 – 300 DPI
# =========================

A4_WIDTH = 2480
A4_HEIGHT = 3508
DPI = 300

# =========================
# CRIAR PASTA DE SAÍDA
# =========================

os.makedirs(OUTPUT_DIR, exist_ok=True)

# =========================
# FUNÇÃO DE AJUSTE
# =========================

def ajustar_fonte(draw, texto, fonte_path, largura_max, tamanho_max, tamanho_min):
    for tamanho in range(tamanho_max, tamanho_min - 1, -1):
        fonte = ImageFont.truetype(fonte_path, tamanho)
        bbox = draw.textbbox((0, 0), texto, font=fonte)
        largura = bbox[2] - bbox[0]
        if largura <= largura_max:
            return fonte
    return ImageFont.truetype(fonte_path, tamanho_min)

# =========================
# CRIAÇÃO DO PDF
# =========================

pagina = Image.new("RGB", (A4_WIDTH, A4_HEIGHT), "white")
draw = ImageDraw.Draw(pagina)

ticket_width = (A4_WIDTH - 2 * MARGEM) // TICKETS_POR_LINHA
ticket_height = (A4_HEIGHT - 2 * MARGEM) // TICKETS_POR_COLUNA

logo = Image.open(LOGO_PATH).convert("RGBA")

for row in range(TICKETS_POR_COLUNA):
    for col in range(TICKETS_POR_LINHA):
        x = MARGEM + col * ticket_width
        y = MARGEM + row * ticket_height

        # Fundo
        draw.rectangle(
            [x, y, x + ticket_width, y + ticket_height],
            fill=COR_FUNDO,
            outline=(0, 0, 0),
            width=3
        )

        # Logo
        logo_size = min(180, ticket_width - 40)
        logo_resized = logo.resize((logo_size, logo_size))
        pagina.paste(
            logo_resized,
            (x + (ticket_width - logo_size) // 2, y + 20),
            logo_resized
        )

        # Nome do item
        fonte_nome = ajustar_fonte(
            draw,
            ITEM_NOME,
            FONTE_TITULO,
            largura_max=ticket_width - 40,
            tamanho_max=90,
            tamanho_min=24
        )

        bbox_nome = draw.textbbox((0, 0), ITEM_NOME, font=fonte_nome)
        nome_largura = bbox_nome[2] - bbox_nome[0]
        nome_altura = bbox_nome[3] - bbox_nome[1]

        nome_y = y + ticket_height // 2

        draw.text(
            (x + (ticket_width - nome_largura) // 2, nome_y),
            ITEM_NOME,
            fill=COR_TEXTO,
            font=fonte_nome
        )

        # Valor
        fonte_valor = ajustar_fonte(
            draw,
            VALOR,
            FONTE_VALOR,
            largura_max=ticket_width - 40,
            tamanho_max=60,
            tamanho_min=20
        )

        bbox_valor = draw.textbbox((0, 0), VALOR, font=fonte_valor)
        valor_largura = bbox_valor[2] - bbox_valor[0]

        draw.text(
            (
                x + (ticket_width - valor_largura) // 2,
                nome_y + nome_altura + ESPACO_ENTRE_NOME_E_VALOR
            ),
            VALOR,
            fill=COR_TEXTO,
            font=fonte_valor
        )

# =========================
# SALVAR PDF
# =========================

pagina.save(OUTPUT_PDF, "PDF", resolution=DPI)
print("PDF gerado com sucesso:", OUTPUT_PDF)
