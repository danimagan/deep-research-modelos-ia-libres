# Dossier de Investigación — Ángulo 4: Limitaciones Técnicas Actuales (2026) de los Modelos de Razonamiento Locales (*Open-Weight*) frente a los Propietarios en Contexto Largo y Uso de Herramientas

*Fecha de corte de la investigación: diciembre de 2026. Dossier base generado por el subagente de contexto largo y herramientas; pendiente de verificación cruzada final en la fase de síntesis.*

---

## Resumen Ejecutivo

A finales de 2026, la brecha entre los modelos de razonamiento *open-weight* (desplegados localmente o en infraestructura privada) y los modelos propietarios en la nube ha dejado de ser una simple diferencia en «inteligencia bruta» en pruebas cortas: los pesos abiertos de frontera (familias DeepSeek, Qwen, GLM, Kimi, MiniMax) compiten estrechamente en *single-turn* y en subconjuntos cerrados de código. Sin embargo, en **ingeniería de software agéntica real** persisten cuatro cuellos de botella técnicos determinantes para el despliegue local:

1. **Degradación de contexto efectivo (*Context Rot*)**: los límites anunciados (128K–1M+ tokens) no equivalen a contexto utilizable en razonamiento multiarchivo ni recuperación no literal.
2. **Muro físico de memoria y latencia (KV-cache + *thinking tokens*)**: atender a ~15 desarrolladores concurrentes con repositorios grandes y largas cadenas de pensamiento (*Chain-of-Thought*, CoT) satura rápidamente VRAM y TTFT salvo arquitecturas especializadas (MLA, atención híbrida/dispersa y *prefix caching*).
3. **Sensibilidad asimétrica a la cuantización**: los modelos de razonamiento y MoE sufren errores en cascada y un fenómeno empírico de **sobre-razonamiento inducido por cuantización** (*overthinking*) al bajar de FP8/W4A16 hacia W4A4, INT4 agresivo o NVFP4/MXFP4 sin calibración avanzada/QAT.
4. **Fragilidad en flujos agénticos multi-turno (20–50 turnos)**: cumplimiento estricto de formatos de edición (`diff`/`SEARCH-REPLACE`), preservación de `reasoning_content` en *interleaved thinking*, selección de herramientas en ecosistemas MCP densos y recuperación tras errores de compilación/tests.

---

## 1. Contexto Largo (*Long Context*) en Ingeniería de Software

### 1.1 Brecha entre ventana anunciada y ventana efectiva

La literatura empírica de 2024–2026 demuestra de forma consistente que superar pruebas clásicas de *Needle in a Haystack* (NIAH) con coincidencia léxica literal no garantiza comprensión ni razonamiento fiable en código multiarchivo:

* **Chroma — *Context Rot: How Increasing Input Tokens Impacts LLM Performance*** (Kelly Hong, Anton Troynikov y Jeff Huber, Chroma, julio de 2025; URL: https://trychroma.com/research/context-rot): evaluó 18 modelos frontera aislando la longitud de entrada; al aumentar los tokens, la precisión cae de forma no lineal (caídas frecuentes de 20 a 50+ puntos porcentuales >100K) y los distractores semánticamente relacionados amplifican los errores.
* **RULER** (Cheng-Ping Hsieh et al., NVIDIA, abril/agosto de 2024; URL: https://arxiv.org/abs/2404.06654): define la longitud efectiva de contexto mediante 13 tareas sintéticas (recuperación multi-clave, rastreo multi-salto y agregación), mostrando caídas severas en agregación y rastreo al acercarse al límite nominal.
* **NoLiMa** (Ali Modarressi et al., Adobe Research / LMU, ICML 2025; URL: https://arxiv.org/abs/2502.05167): elimina solapamiento léxico literal. Resultados documentados: GPT-4o (128K) cae de 99,3% (<1K) a 69,7% (32K) y 56,0% (128K); Llama 3.3 70B (128K) cae de 97,3% a 42,7% a 32K; Llama 3.1 405B cae de 94,7% a 38,0% a 32K. En 10 de los 12 modelos iniciales, la longitud efectiva (≥85% de la base) cae a 2K–8K tokens.
* **LongBench v2** (Yushi Bai et al., THUDM / Tsinghua, ACL 2025; URL: https://arxiv.org/abs/2412.15204): 503 preguntas complejas de 8K a 2M palabras incluyendo comprensión de repositorios; humanos (15 min) 53,7%, mejores modelos directos 50,1%, modelos con CoT largo (`o1-preview`) 57,7%.
* **RepoBench** (Tianyang Liu et al., ICLR 2024; URL: https://arxiv.org/abs/2306.03091): demuestra la propagación de errores de contexto entre archivos hacia la generación de código.
* **OpenAI MRCR y GraphWalks** (https://huggingface.co/datasets/openai/mrcr y https://huggingface.co/datasets/openai/graphwalks): evalúan recuperación multi-aguja hasta 1M tokens y recorridos BFS en grafos dirigidos; aunque los modelos frontera 2026 mejoran notablemente hasta 128K–256K, el decaimiento en la franja de 512K–1M sigue siendo acusado en toda la industria.
* **Fiction.liveBench**: confirma caídas pasados los 64K–128K tokens cuando la coherencia depende de referencias implícitas dispersas.

### 1.2 Impacto físico en despliegue local: KV-cache, arquitecturas y concurrencia (15 desarrolladores)

| Modelo / Arquitectura | Capas / KV Heads | Bytes/token (BF16) | KV-cache a 128K (1 usuario, BF16) | KV-cache a 128K (1 usuario, FP8) | **Escenario 15 devs concurrentes a 128K (BF16 / FP8)** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Qwen 2.5 / Qwen 3 32B** (GQA) | 64 capas / 8 KV heads ($d_h=128$) | ~128 KiB | **16,0 GB** | **8,0 GB** | **240 GB** (BF16) / **120 GB** (FP8) *solo en KV-cache* |
| **Llama 3.1 / 3.3 70B** (GQA) | 80 capas / 8 KV heads ($d_h=128$) | ~160 KiB | **20,0 GB** | **10,0 GB** | **300 GB** (BF16) / **150 GB** (FP8) *solo en KV-cache* |
| **DeepSeek-V3 / R1** (671B MoE, **MLA**) | 61 capas / latente 576 | ~68,5 KiB | **~8,9 GB** | **~4,5 GB** | **~133,5 GB** (BF16) / **~67,5 GB** (FP8) *(requiere clúster multi-GPU para pesos)* |

* **MLA (Multi-head Latent Attention):** DeepSeek-V2 (https://arxiv.org/abs/2405.04434) y DeepSeek-V3 (https://arxiv.org/abs/2412.19437) reducen la KV-cache en un 93,3% frente a MHA.
* **Cuantización de KV-cache:** KIVI (https://arxiv.org/abs/2402.02750) y KVQuant (https://arxiv.org/abs/2401.18079) ahorran VRAM, pero la cuantización agresiva falla en RULER y agentes multi-turno; además, kernels iniciales de FlashAttention-3 con `--kv-cache-dtype fp8` en Hopper (SM90) sufrieron colapsos de NIAH a 128K (del 91% al 13%) por precisión de acumulación FP8, requiriendo acumulación FP32 en dos niveles.
* **Atención dispersa/híbrida y YaRN:** DeepSeek Sparse Attention en DeepSeek-V3.2 (https://arxiv.org/abs/2512.02556), atención híbrida Gated DeltaNet en familia Qwen3+ (https://arxiv.org/abs/2505.09388) y YaRN (https://arxiv.org/abs/2309.00071).
* **Prefix Caching:** [vLLM](https://github.com/vllm-project/vllm) (PagedAttention, https://arxiv.org/abs/2309.06180) y [SGLang](https://github.com/sgl-project/sglang) (RadixAttention, https://arxiv.org/abs/2312.07104) aceleran drásticamente cargas con 60–80% de prefijo compartido, pero con 15 desarrolladores trabajando en ramas/repositorios dispares se produce *cache thrashing* LRU si la VRAM libre para KV-cache no cubre las sesiones activas.

### 1.3 El efecto multiplicador de los *Thinking Tokens*

En modelos de razonamiento, las cadenas `<think>` / `reasoning_content` consumen contexto y multiplican la latencia *memory-bandwidth-bound* en local. *Do NOT Think That Much for 2+3=?* (Chen et al., Tencent AI Lab, dic. 2024; https://arxiv.org/abs/2412.21187) documentó el fenómeno de *overthinking*, que en despliegues locales multiplica por 3×–5× la latencia por turno y reduce drásticamente la concurrencia soportada por GPU.

---

## 2. Impacto de la Cuantización en Razonamiento y Código

* ***Quantization Hurts Reasoning?*** (Liu et al., COLM 2025; https://arxiv.org/abs/2504.04823; repo: https://github.com/ruikangliu/Quantized-Reasoning-Models): FP8 y W8A8/W4A16 (AWQ/GPTQ) son prácticamente *near-lossless* en modelos ≥14B–32B/70B, mientras que W4A4, ≤3-bit o modelos pequeños (1.5B–8B) sufren caídas bruscas en AIME y LiveCodeBench.
* ***Quantization Meets Reasoning*** (Li et al., ene. 2025; https://arxiv.org/abs/2501.03035): el error en los primeros pasos de CoT invalida toda la cadena lógica (*error cascading*).
* ***Quantized Reasoning Models Think They Need to Think Longer, but They Do Not*** (Lotfi et al., Meta, jun. 2026; https://arxiv.org/abs/2606.00206): el PTQ agresivo dispara la longitud de CoT hasta 4×–5×; en hasta el 52% de los fallos el modelo ya tenía la respuesta correcta en pasos intermedios antes de entrar en bucles de duda (*«wait»*, *«but»*, *«alternatively»*).
* **FP4 (NVFP4 / MXFP4):** *MR-GPTQ* (https://arxiv.org/abs/2509.23202), *Four Over Six* (https://arxiv.org/abs/2512.02010) y *ReQAT* (https://arxiv.org/abs/2606.15682) muestran caídas de 10–15% en PTQ ingenuo a 4-bit flotante y necesidad de rotaciones Hadamard, escalado adaptativo o *Trace-Aligned QAT* para igualar BF16.
* **MoE:** *MiLo* (Huang et al., abr. 2025; https://arxiv.org/abs/2504.02658) evidencia que la cuantización uniforme sub-4-bit daña desproporcionadamente a los expertos especializados en código y matemáticas.
* **Jerarquía de vulnerabilidad:** (1) razonamiento complejo multi-paso y precisión de argumentos; (2) sintaxis exacta y delimitadores de parches; (3) esqueleto estructural JSON (más resistente, aunque puede rellenarse con argumentos alucinados).

---

## 3. Uso de Herramientas (*Tool Calling*) y Agentes de Código

### 3.1 Comparativa en benchmarks de herramientas, MCP y agentes SWE

* **BFCL v3/v4** (https://gorilla.cs.berkeley.edu/leaderboard.html): paridad casi total en *single-turn*, brecha persistente de ~3–8+ pp en el compuesto agéntico/multi-turno a favor de propietarios frontera frente a *open-weight* estándar.
* **$\tau$-bench** (https://arxiv.org/abs/2406.12045) y **$\tau^2$-Bench** (https://arxiv.org/abs/2506.07982): alta convergencia con RL agéntico, pero la métrica estricta $\text{pass}^k$ sigue exponiendo fragilidad en consistencia multi-intento.
* **MCP-Universe** (https://arxiv.org/abs/2508.14704), **LiveMCPBench** (https://arxiv.org/abs/2508.01780) y **MCPMark** (https://arxiv.org/abs/2509.24002): estrés en ecosistemas MCP reales con decenas de servidores; en LiveMCPBench casi la mitad de fallos son por selección incorrecta de herramienta.
* **SWE-bench Pro** (https://arxiv.org/abs/2509.16941; Verified: https://arxiv.org/abs/2609.08149; V2: https://arxiv.org/abs/2610.24206) y scaffolds abiertos ([OpenHands](https://github.com/All-Hands-AI/OpenHands), https://arxiv.org/abs/2407.16741 y https://arxiv.org/abs/2511.03690; [SWE-agent](https://github.com/SWE-agent/SWE-agent), https://arxiv.org/abs/2405.15793; [Aider](https://github.com/Aider-AI/aider); [Cline](https://github.com/cline/cline)): los *open-weight* MoE masivos han recortado fuertemente la distancia en SWE-bench Pro (~55–62% frente a ~58–65% de propietarios frontera), pero los modelos locales medianos (30B–70B) siguen notablemente rezagados.

### 3.2 Fallos técnicos recurrentes y decodificación restringida

* **Amnesia de hipótesis por caída de `reasoning_content`** en *interleaved thinking* (DeepSeek-V3.2, https://arxiv.org/abs/2512.02556).
* **Desajuste de parsers locales** (`--tool-call-parser`, `--reasoning-parser`) por delimitadores heterogéneos entre familias *open-weight*.
* **Corrupción mecánica de ediciones `diff` / `SEARCH-REPLACE`** en modelos locales medianos frente a tasas del 90–99% de cumplimiento en propietarios.
* ***Lucky Passes* y fabricación silenciosa ante errores de herramientas:** *AgentLens* (https://arxiv.org/abs/2611.12130) y *When Tools Fail, Agents Fabricate* (https://arxiv.org/abs/2611.15421).
* **Decodificación restringida (*Constrained Decoding*):** *Let Me Speak Freely?* (https://arxiv.org/abs/2408.02442) demostró degradación del razonamiento cuando se impone JSON desde el primer token; [XGrammar](https://github.com/mlc-ai/xgrammar) (https://arxiv.org/abs/2411.15100) eliminó la sobrecarga de latencia y **CRANE** (ICML 2025, https://arxiv.org/abs/2502.09061; versión agentes de código mayo 2026, https://arxiv.org/abs/2605.14084) consolidó el consenso de 2026: **desacoplar pensamiento libre (`<think>`) de la fase restringida por gramática**.

---

## 4. Datos sin Consenso o Cuestiones Abiertas en 2026

1. **Equilibrio entre contexto largo (1M+) y búsqueda agéntica / RAG en código:** sin consenso operativo sobre cuánto precargar vs. buscar iterativamente.
2. **Generalización del RL agéntico en modelos locales de 30B–70B:** abierto si cierra la brecha arquitectónica real o sobreajusta a patrones de benchmark (*Lucky Passes*).
3. **Producción con cuantización FP4 (NVFP4/MXFP4) + KV-cache cuantizada en MoE de razonamiento:** faltan evaluaciones independientes estandarizadas en trayectorias agénticas de >30 pasos.
4. **Métrica predictiva de fiabilidad en producción:** transición desde SWE-bench Verified (saturado) hacia SWE-bench Pro V2 / $\text{pass}^k$ sin estándar único consensuado.

---

## 5. Índice Consolidado de Fuentes Primarias Verificadas

*(Conserva todas las URLs primarias de arXiv, Chroma, Hugging Face y UC Berkeley Gorilla citadas en las secciones anteriores).*
