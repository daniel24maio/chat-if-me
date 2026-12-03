# Textos e Figuras do Banner (WSI - IFMG Campus Ouro Branco)

**Google Slides (cópia editável pronta para apresentação e impressão):**  
https://docs.google.com/presentation/d/1reTojwcsnIO-OwAZyzc2NlQOmgN27vvcMGfgaK6Js1s/edit

---

## Cabeçalho

**Título:**  
Chat Assistente Virtual IFMG: Desenvolvimento e Avaliação de um MVP Baseado em RAG Clássico e Agente MCP

**Autores:**  
Daniel G. D. Silva¹, Ederson N. F. G. Júnior¹

**Instituição:**  
1. Instituto Federal de Minas Gerais (IFMG) - Campus Ouro Branco

---

## Coluna Esquerda

### Introdução
A consulta a normas acadêmicas, matrizes curriculares, estágio e Trabalho de Conclusão de Curso (TCC) exige a leitura de Projetos Pedagógicos de Curso (PPCs) e regulamentos extensos em PDF, gerando dúvidas recorrentes nos estudantes e demandas repetitivas nas secretarias e coordenações. Embora Modelos de Linguagem de Grande Escala (LLMs) facilitem o atendimento em linguagem natural, o uso isolado desses modelos sofre com alucinações factuais, enquanto soluções baseadas em APIs comerciais em nuvem geram custos contínuos e expõem dados institucionais. Este trabalho desenvolve e avalia um assistente virtual acadêmico 100% local e gratuito para o IFMG Campus Ouro Branco, comparando o RAG Clássico ao RAG Agêntico via Model Context Protocol (MCP).

### Desenvolvimento
O sistema foi implementado localmente com modelos abertos no Ollama (qwen3.5:4b para geração e bge-m3 para vetorização) e banco PostgreSQL (pgvector HNSW e busca textual FTS). Os documentos oficiais dos cursos superiores e técnicos passaram por extração, sanitização em oito etapas e fragmentação semântica adaptada a artigos normativos e ementas. Na aplicação web (Figura 1), implementaram-se dois fluxos com streaming SSE e controle de concorrência de GPU: (1) RAG Clássico, com reescrita de consulta e busca híbrida fixa (RRF, α = 0,5); e (2) Agente MCP, que aciona autonomamente a ferramenta de busca somente leitura (α = 0,4) com rastreabilidade das fontes.

### Figura 1 (Print da Aplicação)
* **Arquivo:** `../relampago/print_modo_agente_1_tcc.png`
* **Legenda:** `Figura 1 - Interface web do assistente operando no Modo Agente MCP.`

### Figura 2 (Gráfico de Latência)
* **Arquivo:** `grafico1_latencia_pipeline.png` (também em `.pdf` vetorial e `.svg`)
* **Legenda:** `Figura 2 - Mediana de latência por etapa do pipeline local (n = 267).`

---

## Coluna Direita

### Resultados e Discussões
A avaliação em campo com a comunidade do IFMG Campus Ouro Branco reuniu 291 interações na telemetria (mais de 70% de discentes da graduação e dos cursos técnicos, além de docentes e TAEs) e 40 respostas ao questionário pós-uso. Na Figura 2, a busca híbrida local e o isolamento via MCP registraram custo inferior a 70 ms, com menor latência total no RAG Clássico (6,40 s contra 13,83 s). Em contrapartida, a Figura 3 mostra que o Agente MCP elevou as respostas efetivas de 34,6% para 81,1%, obteve 70,0% da preferência direta dos usuários, 80,6% de fidelidade normativa e mais de 95% de aprovação em velocidade percebida e usabilidade.

### Figura 3 (Gráfico de Cobertura e Percepção)
* **Arquivo:** `grafico2_eficacia_usuarios.png` (também em `.pdf` vetorial e `.svg`)
* **Legenda:** `Figura 3 - Cobertura na telemetria (n = 267) e percepção dos usuários (N = 40) por modo.`

### Conclusões
Comprovou-se a viabilidade de operar um assistente acadêmico confiável, gratuito e com soberania de dados em hardware local. O RAG Clássico mostrou-se ideal para consultas rápidas e determinísticas, enquanto o Agente MCP destacou-se pela cobertura resolutiva e citação transparente das fontes, apresentando apenas 4,5% de falhas de chamada de ferramenta no modelo de 4B parâmetros. Trabalhos futuros incluem avaliação automatizada via RAGAS, modelos de 8B/14B e integração do calendário acadêmico e editais.

### Agradecimentos
Ao IFMG Campus Ouro Branco, ao professor orientador Ederson Júnior pelo acompanhamento contínuo e aos estudantes, docentes e técnicos administrativos que participaram voluntariamente dos testes e avaliações deste trabalho.
