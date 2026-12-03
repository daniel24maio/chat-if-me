import base64
import os
import pymupdf as fitz

base_dir = os.path.dirname(os.path.abspath(__file__))
os.makedirs(base_dir, exist_ok=True)

logo_path = r"c:\projects\chat-if-me\packages\web\src\assets\logo-ifmg.png"
with open(logo_path, "rb") as f:
    logo_b64 = base64.b64encode(f.read()).decode("ascii")

# Tela fiel do Modo Agente MCP baseada na interação real de 05/11/2026 23:11 (telemetria)
svg_print2 = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1264 755" width="1264" height="755" style="background-color: #eef2ee; font-family: 'Segoe UI', Roboto, Arial, sans-serif;">
  <defs>
    <linearGradient id="purpleGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7c3aed"/>
      <stop offset="100%" stop-color="#9333ea"/>
    </linearGradient>
    <linearGradient id="greenGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2f853c"/>
      <stop offset="100%" stop-color="#227130"/>
    </linearGradient>
  </defs>

  <!-- Fundo geral da interface -->
  <rect x="0" y="0" width="1264" height="755" fill="#edf1ed"/>

  <!-- Header branco -->
  <rect x="0" y="0" width="1264" height="106" fill="#ffffff"/>
  <rect x="0" y="103" width="1264" height="3" fill="#2f9e41"/>

  <!-- Logo IFMG real -->
  <image x="34" y="16" width="248" height="68" href="data:image/png;base64,{logo_b64}"/>

  <!-- Título e badge do campus -->
  <text x="304" y="47" font-size="27" font-weight="bold" fill="#111827">Chat Assistente Virtual IFMG</text>
  <rect x="304" y="58" width="186" height="30" rx="15" fill="#ecfdf5" stroke="#86efac" stroke-width="1.5"/>
  <circle cx="322" cy="73" r="4" fill="#16a34a"/>
  <text x="334" y="79" font-size="15" font-weight="bold" fill="#15803d">Campus Ouro Branco</text>

  <!-- Seletor de Modo (Agente MCP ativo) -->
  <text x="748" y="61" font-size="15" font-weight="bold" fill="#6b7280">MODO:</text>
  <rect x="812" y="34" width="286" height="44" rx="22" fill="#f3f4f6" stroke="#e5e7eb" stroke-width="1.5"/>
  <text x="884" y="61" font-size="16" font-weight="bold" fill="#4b5563" text-anchor="middle">RAG Clássico</text>
  <rect x="954" y="38" width="140" height="36" rx="18" fill="#8b2cf5"/>
  <text x="1024" y="62" font-size="16" font-weight="bold" fill="#ffffff" text-anchor="middle">Agente MCP</text>

  <!-- Botões de ação (info / tema) -->
  <circle cx="1132" cy="56" r="20" fill="#eff6ff" stroke="#bfdbfe" stroke-width="1.5"/>
  <text x="1132" y="62" font-size="17" font-weight="bold" fill="#1d4ed8" text-anchor="middle">i</text>
  <circle cx="1186" cy="56" r="20" fill="#fefce8" stroke="#fde68a" stroke-width="1.5"/>
  <circle cx="1186" cy="56" r="8" fill="#eab308"/>

  <!-- Bolha do Usuário (direita) -->
  <rect x="520" y="132" width="676" height="78" rx="16" fill="#2b8a3e"/>
  <text x="546" y="166" font-size="20" fill="#ffffff">Quando um aluno tem direito a fazer segunda chamada?</text>
  <text x="1172" y="196" font-size="14" fill="#d1fae5" text-anchor="end">05/11/2026 23:11</text>

  <!-- Bolha da IA (Agente MCP com Fontes e Feedback) -->
  <rect x="48" y="232" width="1024" height="414" rx="16" fill="#ffffff" stroke="#d1d5db" stroke-width="1.5"/>

  <!-- Texto da Resposta Real -->
  <text x="76" y="270" font-size="18.5" fill="#1f2937">O aluno tem direito a fazer <tspan font-weight="bold">segunda chamada</tspan> se tiver sido impedido de participar</text>
  <text x="76" y="297" font-size="18.5" fill="#1f2937">da avaliação original por motivo justificado (doença ou outro impedimento válido):</text>

  <circle cx="92" cy="332" r="3.5" fill="#1f2937"/>
  <text x="108" y="338" font-size="18" fill="#1f2937"><tspan font-weight="bold">Prazo:</tspan> solicitar em até <tspan font-weight="bold">2 (dois) dias úteis</tspan> após o término do impedimento.</text>

  <circle cx="92" cy="368" r="3.5" fill="#1f2937"/>
  <text x="108" y="374" font-size="18" fill="#1f2937"><tspan font-weight="bold">Documentação:</tspan> apresentar <tspan font-weight="bold">atestado médico</tspan> ou comprovante que justifique a ausência.</text>

  <circle cx="92" cy="404" r="3.5" fill="#1f2937"/>
  <text x="108" y="410" font-size="18" fill="#1f2937"><tspan font-weight="bold">Processo:</tspan> protocolar junto à coordenação, conforme normas da Diretoria de Ensino.</text>

  <text x="76" y="450" font-size="18" fill="#1f2937">Além disso, para participar de segunda chamada ou exame final, exige-se mínimo de</text>
  <text x="76" y="476" font-size="18" fill="#1f2937"><tspan font-weight="bold">75% de frequência</tspan> nas aulas.</text>

  <!-- Linha divisória do rodapé da mensagem -->
  <line x1="76" y1="500" x2="1044" y2="500" stroke="#e5e7eb" stroke-width="1.5"/>

  <!-- Linha 1 Meta: Feedback + Badge Agente MCP -->
  <text x="76" y="534" font-size="15.5" fill="#6b7280">Esta resposta foi útil?</text>
  <rect x="246" y="512" width="42" height="32" rx="8" fill="#dcfce7" stroke="#22c55e" stroke-width="1.5"/>
  <text x="267" y="534" font-size="15" font-weight="bold" fill="#15803d" text-anchor="middle">Sim</text>
  <rect x="298" y="512" width="44" height="32" rx="8" fill="#f3f4f6" stroke="#d1d5db" stroke-width="1.2"/>
  <text x="320" y="534" font-size="15" font-weight="bold" fill="#6b7280" text-anchor="middle">Não</text>

  <!-- Badge roxo: Modo Agente MCP -->
  <rect x="832" y="512" width="212" height="32" rx="16" fill="#f3e8ff" stroke="#c084fc" stroke-width="1.5"/>
  <text x="938" y="533" font-size="15" font-weight="bold" fill="#7e22ce" text-anchor="middle">Modo: Agente MCP</text>

  <!-- Linha 2 Meta: Fontes Oficiais Recuperadas pelo MCP -->
  <text x="76" y="578" font-size="15" font-weight="bold" fill="#374151">Fontes:</text>
  <rect x="142" y="556" width="445" height="32" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.3"/>
  <text x="156" y="577" font-size="14" font-weight="bold" fill="#1d4ed8">NovoregulamentodeensinoIFMG2.pdf (pág. 23, Arts. 119-121)</text>

  <rect x="598" y="556" width="446" height="32" rx="8" fill="#eff6ff" stroke="#93c5fd" stroke-width="1.3"/>
  <text x="612" y="577" font-size="14" font-weight="bold" fill="#1d4ed8">NovoregulamentodeensinoIFMG2.pdf (pág. 24, Arts. 124-127)</text>

  <!-- Timestamp -->
  <text x="1044" y="624" font-size="14" fill="#6b7280" text-anchor="end">05/11/2026 23:11</text>

  <!-- Scrollbar verde à direita -->
  <rect x="1238" y="130" width="7" height="310" rx="3.5" fill="#2f9e41"/>

  <!-- Footer com campo de input -->
  <rect x="0" y="668" width="1264" height="87" fill="#f8faf8"/>
  <line x1="0" y1="668" x2="1264" y2="668" stroke="#e5e7eb" stroke-width="1.5"/>
  <rect x="200" y="688" width="728" height="48" rx="12" fill="#f3f4f6" stroke="#cbd5e1" stroke-width="1.5"/>
  <text x="224" y="719" font-size="18" fill="#9ca3af">Digite sua dúvida...</text>
  <rect x="944" y="688" width="116" height="48" rx="12" fill="#86b88e"/>
  <text x="1002" y="719" font-size="18" font-weight="bold" fill="#ffffff" text-anchor="middle">Enviar</text>
</svg>
"""

svg_path = os.path.join(base_dir, "print_modo_agente_fontes.svg")
png_path = os.path.join(base_dir, "print_modo_agente_fontes.png")

with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg_print2.strip())

svg_doc = fitz.open(stream=svg_print2.encode("utf-8"), filetype="svg")
pdf_bytes = svg_doc.convert_to_pdf()
pdf_doc = fitz.open("pdf", pdf_bytes)
pix = pdf_doc[0].get_pixmap(dpi=200)
pix.save(png_path)
pdf_doc.close()
svg_doc.close()
print(f"Generated Print 2: {png_path} ({pix.width}x{pix.height}, {os.path.getsize(png_path)} B)")

# Também criar uma cópia limpa (sem borda azul externa) do Print 1 original
orig_p1 = r"c:\projects\chat-if-me\tcc\apresentacao\figuras\print_modo_agente.png"
clean_p1 = os.path.join(base_dir, "print_modo_agente_1_tcc.png")
src_doc = fitz.open(orig_p1)
page = src_doc[0]
r = page.rect
# Recorta a borda azul difusa (~68 px esquerda/direita) mantendo toda a interface intacta
crop = fitz.Rect(68, 0, r.width - 68, r.height)
pix1 = page.get_pixmap(clip=crop, dpi=180)
pix1.save(clean_p1)
src_doc.close()
print(f"Generated clean Print 1: {clean_p1} ({pix1.width}x{pix1.height}, {os.path.getsize(clean_p1)} B)")
