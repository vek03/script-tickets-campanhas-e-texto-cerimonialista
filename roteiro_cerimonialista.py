from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm

arquivo = "roteiro_cerimonialista_completo.pdf"

c = canvas.Canvas(arquivo, pagesize=A4)
largura, altura = A4

x = 2 * cm
y = altura - 2 * cm
espacamento = 1.5  # espaçamento entre linhas

def escrever(texto, tamanho=11, negrito=False):
    """Função para escrever texto e pular linhas"""
    global y
    fonte = "Helvetica-Bold" if negrito else "Helvetica"
    c.setFont(fonte, tamanho)
    for linha_texto in texto.split("\n"):
        c.drawString(x, y, linha_texto)
        y -= tamanho * espacamento
        # Se chegar ao final da página, criar nova página
        if y < 2 * cm:
            c.showPage()
            y = altura - 2 * cm
            c.setFont(fonte, tamanho)

# ===============================
# INÍCIO DO ROTEIRO
# ===============================

# Título
escrever("🎤 ROTEIRO DO CERIMONIALISTA", 16, True)
escrever("🦅 Encerramento e Abertura – Clube de Desbravadores Garras de Águia", 12, True)
escrever("📅 31 de janeiro de 2026", 11, True)
escrever("🔔 ABERTURA – 17h00", 12, True)

# Abertura
escrever(
"Cerimonialista:\n"
"Boa tarde a todos!\n"
"Sejam muito bem-vindos ao Encerramento e Abertura do Clube de Desbravadores Garras de Águia.\n"
"É uma alegria imensa receber cada um de vocês para este momento tão especial de celebração, gratidão e compromisso com Deus.\n"
"Para iniciar nossa programação, convidamos três desbravadores para a mensagem musical."
)

# Mensagem Musical
escrever(
"🎶 Mensagem Musical:\n"
"Rumo ao Lar\n"
"Fé Invencível\n"
"Teu Poder\n"
"(Julinha T, Júlia M e Clarinha)"
)

# Boas-vindas
escrever("🌼 BOAS-VINDAS – 17h10", 12, True)
escrever(
"Cerimonialista:\n"
"Convidamos agora Tia Fátima e Marquinhos para nos darem as boas-vindas.\n"
"🙏 Oração Inicial – Marquinhos"
)

# Entrada das bandeiras
escrever("🚩 ENTRADA DAS BANDEIRAS – 17h15", 12, True)
escrever(
"Cerimonialista:\n"
"Convidamos todos a ficarem em pé para a entrada das bandeiras.\n"
"Bandeira do Brasil – Isaac\n"
"Bandeira dos Desbravadores – Kamily\n"
"Bandeira do Clube – Bianca R.\n"
"🎵 (Música de fundo)\n"
"Permanecemos em pé, em sinal de respeito."
)

# Entrada do Clube
escrever("🦅 ENTRADA DO CLUBE – 17h20", 12, True)
escrever(
"Cerimonialista:\n"
"Convidamos agora o Clube de Desbravadores Garras de Águia para sua entrada oficial, por unidades.\n"
"(Entrada das unidades: Colibri, Cisnei, Águia e Diretoria)"
)

# Ideais e Hino
escrever("📜 IDEAIS E HINO – 17h25", 12, True)
escrever(
"Cerimonialista:\n"
"Neste momento, convidamos sete voluntários para a apresentação dos Ideais dos Desbravadores.\n"
"Voto – Júlia T\n"
"Lei – Matheus\n"
"Alvo – Ruan\n"
"Lema – Duda\n"
"Objetivo – Kennedy\n"
"Voto à Bíblia – Clarinha\n"
"Convidamos agora todos os desbravadores para o Hino dos Desbravadores."
)

# Mensagem musical do Clube
escrever("🎶 MENSAGEM MUSICAL DO CLUBE – 17h35", 12, True)
escrever(
"Cerimonialista:\n"
"Daremos continuidade com a mensagem musical do Clube.\n"
"Os voluntários permanecem à frente."
)

# Cermonete
escrever("📖 CERMONETE – 17h40", 12, True)
escrever(
"Cerimonialista:\n"
"Neste momento, ouviremos a Palavra de Deus.\n"
"Convidamos o pregador para trazer o cermonete.\n"
"📌 Durante o cermonete:\n"
"- Diretoria se posiciona para a guarda de honra\n"
"- Desbravadores que serão investidos se organizam do lado de fora, em fileira"
)

# Entrada da Guarda de Honra
escrever("🛡️ ENTRADA DA GUARDA DE HONRA – 18h00", 12, True)
escrever(
"Cerimonialista:\n"
"Convidamos todos a permanecerem atentos para a entrada da Guarda de Honra.\n"
"🎵 (Música)"
)

# Investidura
escrever("✨ INVESTIDURA – 18h05", 12, True)
escrever(
"Cerimonialista:\n"
"Neste momento solene, realizaremos a investidura dos desbravadores.\n"
"➡️ Saída da Guarda de Honra\n"
"➡️ Aspirantes sentam-se no banco à frente\n"
"Chamando os aspirantes por classe:\n"
"Amigo: Júlia T, Bianca\n"
"Companheiro: Kamily, Júlia M\n"
"Pesquisador: Isaac, Ruan\n"
"Pioneiro: Matheus\n"
"Excursionista: Isaac\n"
"Agrupadas: Marquinhos"
)

# Após a investidura
escrever("📣 APÓS A INVESTIDURA", 12, True)
escrever(
"Cerimonialista:\n"
"Convidamos agora a Diretora e os Diretores Associados.\n"
"Convidamos também a Diretoria dos Aventureiros, representada pela Flávia, "
"e os aspirantes a desbravadores para receberem os novos desbravadores."
)

# Encerramento
escrever("🚩 ENCERRAMENTO", 12, True)
escrever(
"Cerimonialista:\n"
"Para os agradecimentos finais e oração, convidamos a Diretora Associada.\n"
"Convidamos também Rosana.\n"
"🙏 Oração Final"
)

# Salvar PDF
c.save()
print("PDF completo gerado com sucesso:", arquivo)
