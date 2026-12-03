import os
import pymupdf as fitz

base_dir = os.path.dirname(os.path.abspath(__file__))
os.makedirs(base_dir, exist_ok=True)

# ==============================================================================
# GRÁFICO 1: LATÊNCIA POR ETAPA DO PIPELINE LOCAL (1200 x 1000)
# ==============================================================================
svg_grafico1 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1000" width="1200" height="1000" style="background-color: #ffffff; font-family: 'Segoe UI', Roboto, Arial, sans-serif;">
  <!-- Card externo -->
  <rect x="8" y="8" width="1184" height="984" rx="18" fill="#ffffff" stroke="#cbd5e1" stroke-width="3"/>

  <!-- Faixa de Título -->
  <rect x="28" y="26" width="1144" height="74" rx="12" fill="#f1f5f9" stroke="#cbd5e1" stroke-width="2"/>
  <text x="600" y="73" font-size="27" font-weight="bold" fill="#0f172a" text-anchor="middle">Desempenho Temporal por Etapa do Pipeline Local (Mediana)</text>

  <!-- Legenda -->
  <rect x="190" y="116" width="820" height="50" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <rect x="235" y="130" width="28" height="22" rx="4" fill="#2563eb"/>
  <text x="275" y="149" font-size="21" font-weight="bold" fill="#1e293b">RAG Clássico (Linear, n = 156)</text>
  <rect x="645" y="130" width="28" height="22" rx="4" fill="#059669"/>
  <text x="685" y="149" font-size="21" font-weight="bold" fill="#1e293b">Agente MCP (Autônomo, n = 111)</text>

  <!-- Grades verticais: x0 = 420, escala 0s a 15s -> 1s = 40px (largura 600px até x=1020) -->
  <g stroke="#cbd5e1" stroke-width="1.8" stroke-dasharray="7,7">
    <line x1="420" y1="188" x2="420" y2="828"/>
    <line x1="540" y1="188" x2="540" y2="828"/>
    <line x1="660" y1="188" x2="660" y2="828"/>
    <line x1="780" y1="188" x2="780" y2="828"/>
    <line x1="900" y1="188" x2="900" y2="828"/>
    <line x1="1020" y1="188" x2="1020" y2="828"/>
  </g>
  <line x1="420" y1="188" x2="420" y2="832" stroke="#475569" stroke-width="2.5"/>
  <line x1="420" y1="828" x2="1040" y2="828" stroke="#94a3b8" stroke-width="2"/>

  <!-- Rótulos do eixo X -->
  <g font-size="20" font-weight="bold" fill="#475569" text-anchor="middle">
    <text x="420" y="858">0 s</text>
    <text x="540" y="858">3 s</text>
    <text x="660" y="858">6 s</text>
    <text x="780" y="858">9 s</text>
    <text x="900" y="858">12 s</text>
    <text x="1020" y="858">15 s</text>
  </g>

  <!-- Grupo 1: Latência Total (Mediana) - RAG 6.40s (256px) | MCP 13.83s (553.2px) -->
  <text x="402" y="246" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="end">Latência Total (Mediana)</text>
  <rect x="420" y="206" width="256" height="32" rx="5" fill="#2563eb"/>
  <text x="688" y="230" font-size="21" font-weight="bold" fill="#1d4ed8">6,40 s</text>
  <rect x="420" y="244" width="553.2" height="32" rx="5" fill="#059669"/>
  <text x="985" y="268" font-size="21" font-weight="bold" fill="#047857">13,83 s</text>

  <!-- Grupo 2: Tempo até o 1º Token (TTFT) - RAG 2.44s (97.6px) | MCP 7.67s (306.8px) -->
  <text x="402" y="372" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="end">Tempo até o 1º Token (TTFT)</text>
  <rect x="420" y="332" width="97.6" height="32" rx="5" fill="#2563eb"/>
  <text x="530" y="356" font-size="21" font-weight="bold" fill="#1d4ed8">2,44 s</text>
  <rect x="420" y="370" width="306.8" height="32" rx="5" fill="#059669"/>
  <text x="739" y="394" font-size="21" font-weight="bold" fill="#047857">7,67 s</text>

  <!-- Grupo 3: Síntese e Geração Final (SSE) - RAG 4.26s (170.4px) | MCP 7.53s (301.2px) -->
  <text x="402" y="498" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="end">Síntese e Geração (SSE)</text>
  <rect x="420" y="458" width="170.4" height="32" rx="5" fill="#2563eb"/>
  <text x="602" y="482" font-size="20" font-weight="bold" fill="#1d4ed8">4,26 s  (mediana: 64 tokens)</text>
  <rect x="420" y="496" width="301.2" height="32" rx="5" fill="#059669"/>
  <text x="733" y="520" font-size="20" font-weight="bold" fill="#047857">7,53 s  (mediana: 466 tokens)</text>

  <!-- Grupo 4: Preparação / Decisão no LLM - RAG 1.12s (44.8px) | MCP 5.91s (236.4px) -->
  <text x="402" y="624" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="end">Reescrita / Decisão no LLM</text>
  <rect x="420" y="584" width="44.8" height="32" rx="5" fill="#2563eb"/>
  <text x="477" y="608" font-size="20" font-weight="bold" fill="#1d4ed8">1,12 s  (reescrita linear)</text>
  <rect x="420" y="622" width="236.4" height="32" rx="5" fill="#059669"/>
  <text x="668" y="646" font-size="20" font-weight="bold" fill="#047857">5,91 s  (decisão autônoma)</text>

  <!-- Grupo 5: Busca Híbrida no Banco - RAG 0.066s (8px min) | MCP 0.056s (8px min) -->
  <text x="402" y="750" font-size="22" font-weight="bold" fill="#0f172a" text-anchor="end">Busca Híbrida (PostgreSQL)</text>
  <rect x="420" y="710" width="10" height="32" rx="4" fill="#2563eb"/>
  <text x="442" y="734" font-size="20" font-weight="bold" fill="#1d4ed8">0,07 s  (66 ms: bge-m3 + pgvector RRF)</text>
  <rect x="420" y="748" width="10" height="32" rx="4" fill="#059669"/>
  <text x="442" y="772" font-size="20" font-weight="bold" fill="#047857">0,06 s  (56 ms: tool MCP via stdio)</text>

  <!-- Rodapé de Destaque -->
  <rect x="28" y="886" width="1144" height="82" rx="12" fill="#ecfdf5" stroke="#6ee7b7" stroke-width="2"/>
  <text x="600" y="921" font-size="21" font-weight="bold" fill="#065f46" text-anchor="middle">Busca híbrida local &lt; 70 ms  •  Vazão Qwen 3.5 (4B): 45,3 tokens/s</text>
  <text x="600" y="952" font-size="20" font-weight="bold" fill="#047857" text-anchor="middle">Velocidade percebida aprovada pelos usuários: 95,0% (RAG) vs. 97,5% (Agente MCP)</text>
</svg>
"""

# ==============================================================================
# GRÁFICO 2: COBERTURA E AVALIAÇÃO COM USUÁRIOS (1200 x 1000)
# ==============================================================================
svg_grafico2 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 1000" width="1200" height="1000" style="background-color: #ffffff; font-family: 'Segoe UI', Roboto, Arial, sans-serif;">
  <!-- Card externo -->
  <rect x="8" y="8" width="1184" height="984" rx="18" fill="#ffffff" stroke="#cbd5e1" stroke-width="3"/>

  <!-- Faixa de Título -->
  <rect x="28" y="26" width="1144" height="74" rx="12" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>
  <text x="600" y="73" font-size="27" font-weight="bold" fill="#1e3a8a" text-anchor="middle">Cobertura na Telemetria e Percepção dos Usuários por Modo</text>

  <!-- Legenda -->
  <rect x="210" y="116" width="780" height="50" rx="10" fill="#f8fafc" stroke="#e2e8f0" stroke-width="1.5"/>
  <rect x="260" y="130" width="28" height="22" rx="4" fill="#2563eb"/>
  <text x="300" y="149" font-size="21" font-weight="bold" fill="#1e293b">Modo RAG Clássico</text>
  <rect x="640" y="130" width="28" height="22" rx="4" fill="#059669"/>
  <text x="680" y="149" font-size="21" font-weight="bold" fill="#1e293b">Modo Agente MCP</text>

  <!-- Grades verticais: x0 = 440, escala 0% a 100% -> 1% = 5.6px (largura 560px até x=1000) -->
  <g stroke="#cbd5e1" stroke-width="1.8" stroke-dasharray="7,7">
    <line x1="440" y1="186" x2="440" y2="828"/>
    <line x1="552" y1="186" x2="552" y2="828"/>
    <line x1="664" y1="186" x2="664" y2="828"/>
    <line x1="776" y1="186" x2="776" y2="828"/>
    <line x1="888" y1="186" x2="888" y2="828"/>
    <line x1="1000" y1="186" x2="1000" y2="828"/>
  </g>
  <line x1="440" y1="186" x2="440" y2="832" stroke="#475569" stroke-width="2.5"/>
  <line x1="440" y1="828" x2="1020" y2="828" stroke="#94a3b8" stroke-width="2"/>

  <!-- Divisor Telemetria vs Questionário -->
  <line x1="40" y1="504" x2="1160" y2="504" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,5"/>
  <rect x="44" y="182" width="196" height="28" rx="6" fill="#e2e8f0"/>
  <text x="142" y="202" font-size="16" font-weight="bold" fill="#334155" text-anchor="middle">TELEMETRIA (n = 267)</text>
  <rect x="44" y="514" width="224" height="28" rx="6" fill="#dbeafe"/>
  <text x="156" y="534" font-size="16" font-weight="bold" fill="#1e40af" text-anchor="middle">QUESTIONÁRIO (N = 40)</text>

  <!-- Rótulos do eixo X -->
  <g font-size="20" font-weight="bold" fill="#475569" text-anchor="middle">
    <text x="440" y="858">0%</text>
    <text x="552" y="858">20%</text>
    <text x="664" y="858">40%</text>
    <text x="776" y="858">60%</text>
    <text x="888" y="858">80%</text>
    <text x="1000" y="858">100%</text>
  </g>

  <!-- Item 1: Taxa de Resposta Efetiva - RAG 34.6% (193.8px) | MCP 81.1% (454.2px) -->
  <text x="422" y="256" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Taxa de Resposta Efetiva</text>
  <rect x="440" y="220" width="193.8" height="28" rx="5" fill="#2563eb"/>
  <text x="645" y="242" font-size="20" font-weight="bold" fill="#1d4ed8">34,6% (54/156)</text>
  <rect x="440" y="253" width="454.2" height="28" rx="5" fill="#059669"/>
  <text x="906" y="275" font-size="20" font-weight="bold" fill="#047857">81,1% (90/111)</text>

  <!-- Item 2: Abstenção Consciente - RAG 65.4% (366.2px) | MCP 14.4% (80.6px) -->
  <text x="422" y="354" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Abstenção Consciente</text>
  <rect x="440" y="318" width="366.2" height="28" rx="5" fill="#2563eb"/>
  <text x="818" y="340" font-size="20" font-weight="bold" fill="#1d4ed8">65,4% (102/156)</text>
  <rect x="440" y="351" width="80.6" height="28" rx="5" fill="#059669"/>
  <text x="532" y="373" font-size="20" font-weight="bold" fill="#047857">14,4% (16/111)</text>

  <!-- Item 3: Aprovação nos Botões - RAG 45.8% (256.5px) | MCP 60.0% (336.0px) -->
  <text x="422" y="452" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Aprovação nos Botões (Chat)</text>
  <rect x="440" y="416" width="256.5" height="28" rx="5" fill="#2563eb"/>
  <text x="708" y="438" font-size="20" font-weight="bold" fill="#1d4ed8">45,8% (11/24)</text>
  <rect x="440" y="449" width="336.0" height="28" rx="5" fill="#059669"/>
  <text x="788" y="471" font-size="20" font-weight="bold" fill="#047857">60,0% (9/15)</text>

  <!-- Item 4: Qualidade Geral - RAG 55.0% (308.0px) | MCP 67.5% (378.0px) -->
  <text x="422" y="584" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Qualidade (Público Geral)</text>
  <rect x="440" y="548" width="308.0" height="28" rx="5" fill="#2563eb"/>
  <text x="760" y="570" font-size="20" font-weight="bold" fill="#1d4ed8">55,0% (nota 3,63/5)</text>
  <rect x="440" y="581" width="378.0" height="28" rx="5" fill="#059669"/>
  <text x="830" y="603" font-size="20" font-weight="bold" fill="#047857">67,5% (nota 3,70/5)</text>

  <!-- Item 5: Qualidade Graduação e Servidores - RAG 70.4% (394.2px) | MCP 77.8% (435.7px) -->
  <text x="422" y="682" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Qualidade (Grad. e Servidores)</text>
  <rect x="440" y="646" width="394.2" height="28" rx="5" fill="#2563eb"/>
  <text x="846" y="668" font-size="20" font-weight="bold" fill="#1d4ed8">70,4% (nota 3,89/5)</text>
  <rect x="440" y="679" width="435.7" height="28" rx="5" fill="#059669"/>
  <text x="888" y="701" font-size="20" font-weight="bold" fill="#047857">77,8% (nota 4,00/5)</text>

  <!-- Item 6: Preferência Direta - RAG 30.0% (168.0px) | MCP 70.0% (392.0px) -->
  <text x="422" y="780" font-size="21" font-weight="bold" fill="#0f172a" text-anchor="end">Preferência Direta de Uso</text>
  <rect x="440" y="744" width="168.0" height="28" rx="5" fill="#2563eb"/>
  <text x="620" y="766" font-size="20" font-weight="bold" fill="#1d4ed8">30,0% (6/20)</text>
  <rect x="440" y="777" width="392.0" height="28" rx="5" fill="#059669"/>
  <text x="844" y="799" font-size="20" font-weight="bold" fill="#047857">70,0% (14/20)</text>

  <!-- Rodapé de Destaque -->
  <rect x="28" y="886" width="1144" height="82" rx="12" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>
  <text x="600" y="921" font-size="21" font-weight="bold" fill="#1e3a8a" text-anchor="middle">80,6% de Fidelidade Normativa  •  95,0% de Aprovação da Interface Web</text>
  <text x="600" y="952" font-size="20" font-weight="bold" fill="#1d4ed8" text-anchor="middle">95,0% apontam redução de leitura manual de PDFs e de atendimentos presenciais</text>
</svg>
"""


def render_svg_to_pdf_and_png(svg_str: str, stem: str):
    svg_path = os.path.join(base_dir, f"{stem}.svg")
    pdf_path = os.path.join(base_dir, f"{stem}.pdf")
    png_path = os.path.join(base_dir, f"{stem}.png")

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_str.strip())

    svg_doc = fitz.open(stream=svg_str.encode("utf-8"), filetype="svg")
    pdf_bytes = svg_doc.convert_to_pdf()
    pdf_doc = fitz.open("pdf", pdf_bytes)
    pdf_doc.save(pdf_path)

    pix = pdf_doc[0].get_pixmap(dpi=250)
    pix.save(png_path)

    pdf_doc.close()
    svg_doc.close()
    print(f"Generated {stem}: PDF ({os.path.getsize(pdf_path)} B), PNG ({pix.width}x{pix.height}, {os.path.getsize(png_path)} B)")


if __name__ == "__main__":
    render_svg_to_pdf_and_png(svg_grafico1, "grafico1_latencia_pipeline")
    render_svg_to_pdf_and_png(svg_grafico2, "grafico2_eficacia_usuarios")
