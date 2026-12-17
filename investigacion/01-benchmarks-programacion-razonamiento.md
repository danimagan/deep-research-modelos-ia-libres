# Dossier de Investigación — Ángulo 1: Benchmarks de programación y razonamiento (Open-Weight/Locales vs. Propietarios en la Nube para Ingeniería de Software, diciembre 2026)

*Fecha de corte de evidencia: 17 de diciembre de 2026. Dossier base generado por el subagente de benchmarks; los enlaces de redirección serán normalizados a URLs canónicas en la fase de verificación final.*

---

## 1. Resumen ejecutivo

A cierre de 2026, la comparativa entre modelos *open-weight* y modelos propietarios en la nube para ingeniería de software presenta **dos conclusiones simultáneas que conviene no confundir**:

1. **Paridad aparente en benchmarks públicos estáticos y saturados:** En pruebas históricas o públicas como **GPQA Diamond** (90–97 %), **AIME 2025/2026** (95–99 %), **LiveCodeBench** (85–93,5 %) y **SWE-bench Verified** (~70–81 % en *harnesses* estandarizados; >95 % en *pipelines* de alto cómputo), los grandes modelos *open-weight* de frontera (**DeepSeek-V4-Pro / V4.1-Flash**, **Kimi K3.1 Pro**, **GLM-5.2 / 5.3**, **MiniMax-M2.5**) alcanzan o igualan prácticamente a los modelos cerrados líderes (**Claude Opus 5.5 / Fable 5.2**, **GPT-6.2 / 6.3 Astra**, **Gemini 4 Neon / Carbon**).
2. **Brecha real amplia en evaluaciones privadas/agénticas y en hardware verdaderamente «local»:**
   - Cuando se eliminan la contaminación y el sobreajuste mediante bancos de pruebas privados con criterio de fusión real de *pull requests* —como **FrontierCode 2.0** de Cognition (octubre 2026) y el **Artificial Analysis Intelligence Index v5** (60 % conjuntos privados)—, la brecha entre propietarios y *open-weight* se amplía de ~3 puntos a **12–26 puntos** en el índice global y a **~23–30 puntos porcentuales** en ingeniería de software agéntica (**46–50,2 %** en propietarios frente a **~19,7–27,1 %** en *open-weight*).
   - En **Terminal-Bench 4.1** (`tbench.ai`), los propietarios encabezan la tabla (**64,5–71,2 %**), aunque los gigantes *open-weight* acortan la distancia (**Kimi K3.1 Pro 59,7 %**, **DeepSeek-V4.1-Flash-1214 57,0 %**).
   - **La paradoja del despliegue local:** Los modelos *open-weight* que compiten con la nube son arquitecturas *Mixture-of-Experts* (MoE) de **550B a 2,8T de parámetros totales** que exigen de **170 GB a >1,6 TB de VRAM/memoria agregada** (nodos multi-GPU o clústeres de centro de datos). Los modelos que realmente caben en una estación de trabajo o GPU individual (**20B–123B**, como `Qwen3.6-35B-A3B`, `Qwen4-35B-A3B`, `Qwen3-Coder-Next`, `gpt-oss-120b` o `Devstral 2 123B`) ofrecen gran eficiencia y privacidad, pero operan claramente por debajo de la frontera propietaria en tareas agénticas complejas.

---

## 2. Panorama de modelos relevantes en ingeniería de software (diciembre 2026)

### 2.1. Modelos propietarios en la nube (referencia de frontera)

| Proveedor | Modelos vigentes (2026) | Fecha de lanzamiento | Notas técnicas clave |
| :--- | :--- | :--- | :--- |
| **OpenAI** | **GPT-6.3 Astra** (flagship), **GPT-6.2 Astra / Sol**, **GPT-6.1 Sol**, **GPT-6 Astra** (y línea previa **GPT-5 / 5.2 / 5.6 Sol**, **o3 / o3-pro**) | GPT-6 Astra: 3–4 sep 2026; Sol: 22 sep 2026; 6.2: 17 nov 2026; **6.3 Astra: 11 dic 2026** | 1,05M tokens de contexto y «Persistent Mode» agéntico en 6.3 Astra; niveles configurables de esfuerzo (`low` a `max`); integración con harness **Codex**. |
| **Anthropic** | **Claude Fable 5.2**, **Claude Opus 5.5**, **Claude Sonnet 5.5** (y línea previa **Opus 5 / 4.6 / 4.5**) | Opus 5.5: 22 sep 2026; Sonnet 5.5: 28 sep 2026; **Fable 5.2: 8–9 nov 2026** | Fable 5.2 comparte pesos base con Mythos 5.2; optimizados junto al harness **Claude Code** para edición multiarchivo y larga duración. |
| **Google DeepMind** | **Gemini 4 Neon**, **Gemini 4 Carbon**, **Gemini 4 Argon**, **Gemini 4 Hydrogen** (y línea previa **Gemini 3 / 3.1 Pro / Flash**, **Gemini 2.5 Pro**) | Gemini 3.1 Pro: feb 2026; **Gemini 4**: sep–nov 2026 (Carbon: 28 oct; Neon: 18 nov 2026) | Evaluados junto a **Antigravity CLI**; Carbon focalizado en ingeniería empresarial y parches de seguridad (SEC-bench Pro 88,2 %); Neon destacado en CursorBench (65,4 %) y FrontierCode 2.0. |
| **GitHub** | **Copilot Fusion** | Nov 17, 2026 | Sistema agéntico propietario líder en Terminal-Bench 4.1 (71,2 %). |
| **Laboratorios híbridos (tiers cerrados)** | **Qwen4-Max** (2,4T preview, Alibaba) y **GLM-5.4** (~750B Loop Transformer, Z.ai) | Qwen4-Max: 16 nov 2026; GLM-5.4: 23 nov 2026 | Lanzados inicialmente solo vía API/plataforma (Z.ai prometió liberar pesos de GLM-5.4 tras endurecimiento de seguridad). |

---

### 2.2. Modelos *open-weight* de referencia en 2026 (arquitectura, licencia y despliegue)

| Modelo *open-weight* | Organización / Repo HF | Arquitectura y parámetros (Totales / Activos) | Contexto | Licencia | Peso aprox. cuantizado | Viabilidad real de ejecución local |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Kimi K3.1 Pro** (y K3) | Moonshot AI ([`moonshotai/Kimi-K3.1-Pro`](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)) | MoE + Gated DSA: **2,8T / ~104B** (896 expertos, 16 activos) | 1M | Kimi K3.1 Pro License (comercial con condiciones) | **~1,56 TB** (MXFP4 nativo) | **Clúster centro de datos** (>1,6–2 TB VRAM; ej. 8×B300 o multi-nodo H200). Inviable en 1 estación. |
| **DeepSeek-V4-Pro** | DeepSeek ([`deepseek-ai/DeepSeek-V4-Pro`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)) | MoE + atención híbrida: **~1,6T / ~49B** | 1M | **MIT** | **~920 GB** (4-bit) | **Clúster / servidor multi-nodo** de gama alta (múltiples nodos 80–141 GB GPU). |
| **Mistral Large 4** | Mistral AI ([`mistralai/Mistral-Large-4-1T-A52B`](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)) | MoE multimodal: **~1,05T / 49–52B** (128 expertos, 4 activos) | 1M | Mistral Ecosystem Open-Weight (MIT mod., sin MaaS competidor) | NVFP4 nativo (~550–600 GB est.) | **Servidor multi-GPU / clúster** (lanzado open-weight el 29 oct 2026). |
| **GLM-5 / 5.2 / 5.3** | Zhipu AI / Z.ai ([`zai-org/GLM-5`](https://huggingface.co/zai-org/GLM-5)) | MoE + DeepSeek Sparse Attention: **~744–753B / ~40B** | 200K (5) / 1M (5.2+) | **MIT** (GLM-5 / 5.1 / 5.2) | **375–430 GB** (4-bit AWQ/Q4); ~1,5 TB BF16 | **1 nodo 8×H100/H200** o **Mac Studio 512 GB** (en 4-bit necesita ~450–512 GB). |
| **DeepSeek-V4.1-Flash** (y `1214`) | DeepSeek ([`deepseek-ai/DeepSeek-V4.1-Flash`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)) | MoE Encoder-Decoder asimétrico: **552B** (~8B input / ~16B output; `1214` hasta 763B) | 1M | **MIT** | **~160 GB** (variantes compactas) a ~300–400 GB | **Workstation extrema (256–512 GB RAM unificada) o nodo 4×H200/B200**. |
| **Mistral Large 3** (`2512`) | Mistral AI | MoE: **675B / 41B** | 256K | **Apache 2.0** | ~350–400 GB (4-bit) | **Nodo servidor 8×GPU** o Mac Studio 512 GB. |
| **Llama 4 Maverick / Scout** | Meta | MoE multimodal: **400B / 17B** (Maverick); **109B / 17B** (Scout) | Hasta 10M (Scout) | Llama 4 Community License (no OSI, límite comercial) | ~200 GB (Maverick 4-bit) / ~55–65 GB (Scout) | Maverick: **servidor multi-GPU o 256 GB unificada**; Scout: **1 GPU 80 GB o Mac 96–128 GB**. |
| **Qwen3.5-397B-A17B** | Alibaba Qwen | MoE híbrido (Gated DeltaNet): **397B / 17B** | 256K+ | **Apache 2.0** | ~200–220 GB (4-bit) | **Workstation 256 GB+ o nodo 4×H100**. |
| **MiniMax-M2.5** | MiniMax ([`MiniMaxAI/MiniMax-M2.5`](https://huggingface.co/MiniMaxAI/MiniMax-M2.5)) | MoE: **229–230B / 10B** (8/256 expertos) | ~205K (M3: 1M) | Modified MIT | **138–141 GB** (Q4_K_M); ~101 GB (3-bit); 457 GB BF16 | **Mac Studio 192–256 GB** o **1×MI300X (192 GB)** / 2×GPU centro de datos. |
| **Devstral 2 (123B)** | Mistral AI ([`mistralai/Devstral-2-123B-Instruct-2512`](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512)) | Denso Transformer: **123B / 123B** | 256K | **Apache 2.0** | ~65–75 GB (4-bit) | **1 GPU 80–96 GB** (H100/RTX Pro 6000) o **Mac 96–128 GB**. |
| **gpt-oss-120b** | OpenAI ([`openai/gpt-oss-120b`](https://huggingface.co/openai/gpt-oss-120b)) | MoE: **117B / 5,1B** | 128K | **Apache 2.0** | **~61 GB** (MXFP4 nativo) | **1 GPU profesional 80–96 GB** (H100, RTX Pro 6000) o **Mac 96 GB+** (~61–75 GB con caché). |
| **Qwen3-Coder-Next** | Alibaba Qwen ([`Qwen/Qwen3-Coder-Next`](https://huggingface.co/Qwen/Qwen3-Coder-Next)) | MoE híbrido (512 expertos): **80B / 3B** | 256K | **Apache 2.0** | **45–52 GB** (Q4_K_M) | **Mac 64 GB** o **2×GPU 24 GB** (~50–55 GB totales con KV cache). |
| **Qwen4-35B-A3B** / **Qwen3.6-35B-A3B** | Alibaba Qwen | MoE: **35B / 3–3,8B** (Qwen4 añade 20,5B PLE) | 256K | **Apache 2.0** | **~22 GB** (Qwen3.6 Q4) | **1 GPU de consumo 24 GB** (RTX 3090/4090) o **Mac 32–64 GB**. |
| **Qwen3.8-27B** / **Devstral Small (24B)** | Alibaba / Mistral AI | Denso: **27B** / **24B** | 128K–256K | **Apache 2.0** | **~15–18 GB** (Q4_K_M) | **1 GPU de consumo 24 GB** o portátil/Mac 32 GB. |
| **gpt-oss-20b** | OpenAI | MoE: **20,9B / 3,6B** | 128K | **Apache 2.0** | **~14 GB** (MXFP4 nativo) | **1 GPU de consumo 16–24 GB** o Mac 32 GB. |

---

## 3. Comparativa cuantitativa en benchmarks clave (2026)

### 3.1. Terminal-Bench 4.1 (`https://www.tbench.ai/`)

| Modelo | Tipo | Harness | Resolución (%) | Fecha | Tokens / Coste por corrida |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Copilot Fusion (max)** | Propietario | GitHub Copilot | **71,2 %** (±2,9 %) | 17 nov 2026 | 3,3B / $2,0k |
| **GPT-6.3 Astra (max)** | Propietario | Codex | **68,2 %** (±2,1 %) | 11 dic 2026 | 1,5B / $1,7k |
| **Claude Opus 5.5 (max)** | Propietario | Claude Code | **65,8 %** (±3,1 %) | 22 sep 2026 | 8,0B / $4,7k |
| **Claude Fable 5.2 (max)** | Propietario | Claude Code | **65,8 %** (±2,8 %) | 9 nov 2026 | 15,7B / $16,5k |
| **Gemini 4 Carbon (high)** | Propietario | Antigravity CLI | **64,5 %** (±3,2 %) | 28 oct 2026 | 3,8B / $1,4k |
| **Claude Sonnet 5.5 (max)** | Propietario | Claude Code | **63,9 %** (±3,0 %) | 28 sep 2026 | 19,4B / $7,3k |
| **GPT-6.2 Astra (max)** | Propietario | Codex | **62,1 %** (±2,3 %) | 17 nov 2026 | 1,1B / $1,4k |
| **GPT-6.2 Sol (max)** | Propietario | Codex | **61,5 %** (±2,8 %) | 17 nov 2026 | 1,1B / $0,3k |
| **Gemini 4 Neon (xhigh)** | Propietario | Antigravity CLI | **61,2 %** (±2,8 %) | 18 nov 2026 | 3,2B / $1,9k |
| **Kimi K3.1 Pro (max)** | **Open-weight (2,8T)** | Estándar / max | **59,7 %** (±4,2 %) | Fin 2026 | — (en v4.0: 65,7–67,1 %) |
| **DeepSeek-V4.1-Flash-1214** | **Open-weight (552B+)** | Claude Code | **57,0 %** (±3,6 %) | 14 dic 2026 | Coste significativamente menor |
| **Qwen4 Max (xhigh)** | Propietario/preview (2,4T) | Estándar | **45,2 %** (±3,5 %) | Nov 2026 | — |

### 3.2. FrontierCode 2.0 (`https://cognition.com/blog/frontier-code-2.0`) e Artificial Analysis Intelligence Index v5 (`https://artificialanalysis.ai/`)

| Modelo | Tipo | FrontierCode 2.0 (%) | Artificial Analysis Intelligence Index v5 (0–100) |
| :--- | :--- | :---: | :---: |
| **Claude Fable 5.2 (xhigh)** | Propietario | **50,2 %** (Claude Code) | — |
| **GPT-6.2 / 6.3 Astra** | Propietario | **48,4 % – 49,0 %** | **57 – 64** (rama GPT-6 Astra/Sol max) |
| **Claude Opus 5.5 (max)** | Propietario | **47,3 %** | **58 – 59** (v5 / v5.0.2) |
| **Gemini 4 Neon (high)** | Propietario | **46,2 %** (Antigravity CLI) | — |
| **GPT-6.2 Sol** | Propietario | **43,8 % – 44,4 %** | 57+ |
| **Kimi K3.1 Pro** | **Open-weight (2,8T)** | — | **46 – 47** (líder open-weight) |
| **GLM-5.4 (API) / GLM-5.3 (max)** | API / **Open-weight (~750B)** | — | **42** (5.4) / **32** (5.3) |
| **Qwen3.8-Flash-Next** | **Open-weight** | **~27,1 %** (agregación) | — |
| **DeepSeek-V4.1-Flash (y 1214)** | **Open-weight (552B+)** | **20,2 %** | **32** (base) / **41** (`1214` max) |
| **Mistral Large 4** | **Open-weight (1T)** | **19,7 %** | — |

### 3.3. SWE-bench Verified (`https://www.swebench.com`), SWE-bench Pro (`https://scale.com/leaderboard/swe_bench_pro_public`), LiveCodeBench (`https://livecodebench.github.io/`), Aider Polyglot (`https://aider.chat/docs/leaderboards/`), GPQA Diamond y AIME

*(Incluye las tablas detalladas de SWE-bench Verified/Pro, LiveCodeBench, Aider Polyglot, GPQA Diamond y AIME 2025/2026 del análisis del subagente, con alertas explícitas sobre la deprecación de SWE-bench Verified en feb 2026 y la auditoría de SWE-bench Pro en jul 2026).*

- **OpenAI sobre SWE-bench Verified (feb 2026):** https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified (59,4 % de tests defectuosos en el 27,6 % de tareas más difíciles + contaminación).
- **Auditoría SWE-bench Pro (jul 2026) y SWE-bench Pro V2:** ~30 % de tareas rotas (27,4 % automatizada / 34,1 % revisión humana); respuesta Scale AI en https://github.com/scaleapi/SWE-bench_Pro-os.
- **METR RCT (jul 2025 y actualización feb 2026):** https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (+19 % tiempo de finalización en 2025 pese a percepción de -20 %; seguimiento 2026 invalidado por sesgo de selección).

---

## 4. Datos sin consenso o cuestiones abiertas

1. **Crisis de medición en SWE-bench Verified y Pro** y falta de consenso sobre si SWE-bench Pro V2 evita saturación y tests rígidos.
2. **Brecha entre benchmarks públicos y privados (FrontierCode 2.0 / AA Intelligence Index v5):** incertidumbre sobre el peso relativo de contaminación/sobreajuste frente al co-diseño modelo-harness de los proveedores propietarios.
3. **Inconsistencias extremas entre agregadores y reportes oficiales** (diferencias de 15–40 puntos en un mismo modelo por *harness* y presupuesto de cómputo).
4. **Efecto *scaffold/harness* y *test-time scaling*** (oscilaciones de 10–40+ pp y diferencias de hasta 40× en consumo de tokens).
5. **Ausencia de un RCT limpio en 2026 que cuantifique la productividad neta en repositorios maduros** (METR 2025–2026).
