# 📊 Modelos de Razonamiento Locales (*Open-Weight*) frente a Modelos Propietarios en la Nube para Equipos de Ingeniería de Software (2026)

*Informe comparativo exhaustivo — Fecha de corte: 17 de diciembre de 2026*  
*Ámbito de referencia: equipo europeo de ingeniería de software de 15 desarrolladores (España / UE)*

---

## 🎯 Resumen Ejecutivo y Veredicto Estratégico

A cierre de 2026, la decisión entre desplegar modelos de razonamiento locales (*open-weight*) o consumir modelos propietarios en la nube ha dejado de ser una discusión binaria sobre «calidad frente a coste». El análisis independiente de cuatro ejes —**benchmarks verificados en fuentes primarias**, **coste total de propiedad (TCO) para 15 desarrolladores**, **cumplimiento normativo europeo (RGPD / AI Act)** y **límites técnicos en contexto largo y uso de herramientas**— revela cuatro conclusiones estructurales que desmontan los lugares comunes habituales:

1. **La brecha real en ingeniería agéntica es mucho mayor de lo que sugieren los benchmarks públicos saturados:** En pruebas públicas clásicas (**GPQA Diamond**, **AIME**, **LiveCodeBench**, **SWE-bench Verified**), los gigantes *open-weight* de finales de 2026 (**Kimi K3.1 Pro**, **DeepSeek-V4-Pro / V4.1-Flash**, **GLM-5.2/5.3**, **MiniMax-M2.5**) aparentan paridad con los modelos propietarios de frontera (**Claude Fable 5.2 / Opus 5.5**, **GPT-6.2 / 6.3 Astra**, **Gemini 4 Neon / Carbon**). Sin embargo, en evaluaciones privadas anti-contaminación basadas en *pull requests* reales (**FrontierCode 2.0** y **Artificial Analysis Intelligence Index v5**, 60 % conjuntos privados), la ventaja propietaria se amplía a **12–26 puntos globales** y a **23–30 puntos porcentuales en código agéntico** (~46–50,2 % frente a ~19,7–27,1 %).
2. **La «paradoja del despliegue local» rompe la premisa de que *open-weight* equivale a local:** Los únicos modelos *open-weight* capaces de competir en la franja alta agéntica son arquitecturas *Mixture-of-Experts* (MoE) de **550B a 2,8T de parámetros totales** que requieren entre **300 GB y >1,6 TB de VRAM residente** (clústeres multi-GPU de centro de datos). Los modelos que realmente caben en hardware local asumible para una pyme de 15 desarrolladores (**24B–123B**, o MoE medianos cuantizados) operan varios escalones por debajo en contexto largo, edición multiarchivo y recuperación ante errores.
3. **Para 15 desarrolladores, el hardware *on-premise* profesional no se justifica solo por ahorro económico:** Con costes europeos realistas (amortización a 3 años, *colocation* en Madrid, electricidad Eurostat `nrg_pc_205`, soporte OEM y **0,25–0,50 FTE de MLOps**), un nodo profesional **4× RTX PRO 6000 Blackwell (384 GB)** cuesta **€83.727/año** (€465/dev/mes) y un **8× H200 HGX (1.128 GB)** alcanza **€246.099/año** (€1.367/dev/mes), sin alta disponibilidad N+1. En escenarios moderados o intensivos, las APIs comerciales con *prompt caching* (**€5.193–€36.929/año**) y los planes por asiento (**€6.554–€33.610/año**) resultan entre **2,3× y 10× más baratos**. Incluso en uso agéntico extremo, las APIs *serverless open-weight* (**€27.451/año**) o las GPUs dedicadas europeas apagadas fuera de horario laboral (**€36.562–€57.226/año**) baten económicamente al *on-premise* propio.
4. **La soberanía jurídica y el aislamiento *air-gapped* son los únicos motores determinantes del despliegue propio — pero añaden responsabilidades nuevas:** Aunque el **EU-US Data Privacy Framework (DPF)** sigue vigente tras la sentencia *Latombe* (`T-553/23`), la apelación `C-703/25 P` ante el TJUE y la exposición extraterritorial al **US CLOUD Act** (admitida bajo juramento por Microsoft Francia en junio de 2025) impiden que la mera «residencia UE» en hiperescaladores estadounidenses baste para sectores críticos o secretos industriales estrictos. A cambio, autoalojar modelos *open-weight* elimina toda **indemnización de propiedad intelectual** y traslada a la empresa el riesgo de cadena de suministro y vulnerabilidades críticas de inferencia (`CVE-2026-4372`, `CVE-2026-3059`).

> 💡 **Veredicto práctico para 15 desarrolladores en la UE (2026)**
>
> Salvo requisito regulatorio o contractual de aislamiento físico (*air-gap*) o soberanía absoluta frente al US CLOUD Act, la arquitectura óptima en 2026 **no es 100 % local**, sino **híbrida**: modelos propietarios de frontera vía **VPC europea con ZDR** (AWS Bedrock / Google Vertex AI / Azure Foundry UE o API con residencia UE y DPA) para ingeniería compleja y agentes multiarchivo, combinados selectivamente con modelos *open-weight* (en GPU dedicada europea —OVHcloud/Hetzner— o estación local de apoyo) para autocompletado, código altamente confidencial o cargas de alto volumen sensibles al precio.

---

## 📈 1. Benchmarks de Programación y Razonamiento (Ángulo 1)

### 1.1. Taxonomía real de modelos relevantes en ingeniería de software (diciembre 2026)

La oferta de finales de 2026 divide claramente el ecosistema en **tres escalones físicos y de capacidad**: (a) modelos propietarios en la nube co-diseñados con sus propios *harnesses* agénticos; (b) gigantes *open-weight* MoE de centro de datos (>500B–2,8T parámetros totales); y (c) modelos *open-weight* verdaderamente ejecutables en 1–4 GPUs locales (20B–235B).

#### Modelos propietarios de frontera (referencia en la nube)

| Proveedor | Modelos vigentes (dic 2026) | Harness nativo de referencia | Rasgos técnicos destacados |
| :--- | :--- | :--- | :--- |
| **OpenAI** | **GPT-6.3 Astra** (11 dic 2026), **GPT-6.2 Astra / Sol**, **o3**, **o4-mini** | Codex | 1,05M tokens de contexto y *Persistent Mode* agéntico en 6.3 Astra; esfuerzo configurable (`low`–`max`). |
| **Anthropic** | **Claude Fable 5.2** (nov 2026), **Claude Opus 5.5**, **Claude Sonnet 5.5** | Claude Code | Co-diseño estrecho con agente de terminal/edición multiarchivo; 1M de contexto y *prompt caching* agresivo. |
| **Google DeepMind** | **Gemini 4 Neon / Carbon / Argon / Hydrogen** (sep–nov 2026), **Gemini 3.1 Pro** | Antigravity CLI | Carbon focalizado en ingeniería empresarial y parches de seguridad; Neon destacado en edición de repositorios. |
| **GitHub** | **Copilot Fusion** (nov 2026) | GitHub Copilot | Sistema agéntico propietario líder en Terminal-Bench 4.1. |

#### Modelos *open-weight* de referencia y su viabilidad real de despliegue local

> ⚠️ **Regla física ineludible de los modelos MoE en inferencia local**
>
> Aunque un modelo *Mixture-of-Experts* active solo 10B–104B parámetros por token (acelerando el cómputo), **el 100 % de sus parámetros totales debe residir en VRAM o memoria unificada**, ya que el enrutador puede activar cualquier experto en cada paso de generación.

| Modelo *open-weight* | Organización / Repositorio | Parámetros (Totales / Activos) | Contexto | Licencia | Peso aprox. cuantizado | Viabilidad real de ejecución |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| **Kimi K3.1 Pro** | Moonshot AI ([`moonshotai/Kimi-K3.1-Pro`](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)) | MoE + Gated DSA: **2,8T / ~104B** | 1M | Comercial con condiciones | ~1,56 TB (MXFP4) | **Clúster centro de datos** (>1,6–2 TB VRAM). Inviable en local pyme. |
| **DeepSeek-V4-Pro** | DeepSeek ([`deepseek-ai/DeepSeek-V4-Pro`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro)) | MoE híbrido: **~1,6T / ~49B** | 1M | **MIT** | ~920 GB (4-bit) | **Clúster multi-nodo**. |
| **Mistral Large 4** | Mistral AI ([`mistralai/Mistral-Large-4-1T-A52B`](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B)) | MoE multimodal: **~1,05T / 49–52B** | 1M | MIT modificada (sin MaaS) | ~550–600 GB (NVFP4) | **Servidor multi-GPU / clúster**. |
| **GLM-5 / 5.2 / 5.3** | Zhipu AI / Z.ai ([`zai-org/GLM-5`](https://huggingface.co/zai-org/GLM-5)) | MoE + DSA: **~744–753B / ~40B** | 200K–1M | **MIT** | 375–430 GB (4-bit) | **1 nodo 8× GPU** (768 GB+) o Mac Studio 512 GB (monousuario). |
| **DeepSeek-V4.1-Flash** | DeepSeek ([`deepseek-ai/DeepSeek-V4.1-Flash`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash)) | MoE asimétrico: **552B+** (8B in / 16B out) | 1M | **MIT** | ~160–400 GB según variante | **Nodo 4×–8× GPU** de alta VRAM. |
| **MiniMax-M2.5** | MiniMax ([`MiniMaxAI/MiniMax-M2.5`](https://huggingface.co/MiniMaxAI/MiniMax-M2.5)) | MoE: **230B / 10B** | ~205K | Modified MIT | 138–141 GB (Q4) | **2× GPU 96 GB / 1× MI300X** o workstation 256 GB. |
| **Devstral 2 (123B)** | Mistral AI ([`mistralai/Devstral-2-123B-Instruct-2512`](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512)) | Denso: **123B / 123B** | 256K | **Apache 2.0** | ~65–75 GB (4-bit) | **1× GPU 96 GB** (monousuario) o **2×–4× GPU** (15 devs). |
| **gpt-oss-120b** | OpenAI ([`openai/gpt-oss-120b`](https://huggingface.co/openai/gpt-oss-120b)) | MoE: **117B / 5,1B** | 128K | **Apache 2.0** | ~61 GB (MXFP4) | **1× GPU 80–96 GB** (monousuario) o **2×–4× GPU** (equipo). |
| **Qwen3-Coder-Next** | Alibaba Qwen ([`Qwen/Qwen3-Coder-Next`](https://huggingface.co/Qwen/Qwen3-Coder-Next)) | MoE híbrido: **80B / 3B** | 256K | **Apache 2.0** | 45–52 GB (Q4) | **Mac 64 GB** o **1×–2× GPU servidor**. |
| **Qwen3.6-35B-A3B / Qwen3.8-27B / Devstral Small 24B** | Alibaba / Mistral AI | MoE 35B/3B o denso 24B–27B | 128K–256K | **Apache 2.0** | 15–22 GB (Q4) | **1× GPU 24 GB** (estación individual) o nodo compacto para equipo. |

### 1.2. Evaluaciones privadas y agénticas: «la prueba ácida» de 2026

Para sortear la contaminación de repositorios públicos, la industria en 2026 converge hacia **Terminal-Bench 4.1** ([tbench.ai](https://www.tbench.ai/)), **FrontierCode 2.0** ([Cognition](https://cognition.com/blog/frontier-code-2.0), 132 tareas privadas evaluadas con criterio real de fusión de *pull request*) y el **Artificial Analysis Intelligence Index v5** ([artificialanalysis.ai](https://artificialanalysis.ai/), con un 60 % de conjuntos de datos privados).

| Modelo | Tipo / Despliegue | Terminal-Bench 4.1 (`pass@1`) | FrontierCode 2.0 (%) | AA Intelligence Index v5 (0–100) | Coste / Tokens observados (TB 4.1) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Copilot Fusion (max)** | Propietario (nube) | **71,2 %** (±2,9 %) | — | — | 3,3B tok / $2,0k |
| **GPT-6.3 Astra (max)** | Propietario (nube) | **68,2 %** (±2,1 %) | **48,4–49,0 %** *(6.2/6.3)* | **57–64** *(rama GPT-6)* | 1,5B tok / $1,7k |
| **Claude Fable 5.2 (max/xhigh)** | Propietario (nube) | **65,8 %** (±2,8 %) | **50,2 %** | — | 15,7B tok / $16,5k |
| **Claude Opus 5.5 (max)** | Propietario (nube) | **65,8 %** (±3,1 %) | **47,3 %** | **58–59** | 8,0B tok / $4,7k |
| **Gemini 4 Carbon (high)** | Propietario (nube) | **64,5 %** (±3,2 %) | — | — | 3,8B tok / $1,4k |
| **Claude Sonnet 5.5 (max)** | Propietario (nube) | **63,9 %** (±3,0 %) | — | — | 19,4B tok / $7,3k |
| **GPT-6.2 Sol (max)** | Propietario (nube) | **61,5 %** (±2,8 %) | **43,8–44,4 %** | 57+ | 1,1B tok / $0,3k |
| **Gemini 4 Neon (high/xhigh)** | Propietario (nube) | **61,2 %** (±2,8 %) | **46,2 %** | — | 3,2B tok / $1,9k |
| **Kimi K3.1 Pro (max)** | *Open-weight* (**2,8T clúster**) | **59,7 %** (±4,2 %) | — | **46–47** *(líder abierto)* | — |
| **DeepSeek-V4.1-Flash-1214** | *Open-weight* (**552B+ nodo**) | **57,0 %** (±3,6 %) | **20,2 %** *(base)* | **32** (base) / **41** (`1214`) | Menor coste relativo |
| **GLM-5.3 (max)** | *Open-weight* (**~750B nodo**) | — | — | **32** *(GLM-5.4 API: 42)* | — |
| **Qwen3.8-Flash-Next** | *Open-weight* | — | **~27,1 %** | — | — |
| **Mistral Large 4** | *Open-weight* (**1,05T clúster**) | — | **19,7 %** | — | — |

Dos hallazgos destacan de esta tabla: primero, al pasar de conjuntos públicos a privados (AA Index v5 y FrontierCode 2.0), la brecha entre propietarios y *open-weight* salta de ~3 puntos a **12–26 puntos globales** y a **23–30 puntos en ingeniería de software real**; segundo, el cómputo en tiempo de inferencia (*test-time scaling*) distorsiona la eficiencia: **GPT-6.3 Astra** logra 68,2 % con 1,5B tokens ($1,7k) y **GPT-6.2 Sol** logra 61,5 % con $0,3k, mientras **Claude Fable 5.2** consume 15,7B tokens ($16,5k) para lograr 65,8 %.

### 1.3. Benchmarks públicos clásicos: aparente paridad y crisis de validez

En los benchmarks públicos tradicionales ([swebench.com](https://www.swebench.com), [Scale SWE-bench Pro](https://scale.com/leaderboard/swe_bench_pro_public), [LiveCodeBench](https://livecodebench.github.io/), [Aider Polyglot](https://aider.chat/docs/leaderboards/)), los grandes *open-weight* alcanzan cotas prácticamente indistinguibles de la nube:

| Modelo | Tipo / Escala local | SWE-bench Verified (oficial / estand.) | SWE-bench Pro | LiveCodeBench (`pass@1`) | GPQA Diamond | AIME 2025/2026 |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **GPT-6 Astra / GPT-5 / o3** | Propietario | 73,4–73,6 % *(GPT-5.2)*; retirado en feb 2026 | Retirado jul 2026 | **88,6–91,5 %** | **96,0–97,0 %** | **97–99 %** |
| **Claude Opus 5.5 / Fable 5.2** | Propietario | ~97,0 % *(Vals AI sin tope)* | 89,9–93,0 % *(máx.)* | **84,5–90,3 %** | **90,2–95,4 %** | — |
| **Gemini 4 / Gemini 3.1 Pro** | Propietario | ~80,6 % *(3.1 Pro)* | — | **79,0–85,7 %** *(G4)* | **~96,5 %** | ~97–99 % |
| **DeepSeek-V4-Pro** | *Open-weight* (1,6T clúster) | **80,6 %** (HF oficial) / ~96,4 % (Vals AI) | **55,4 %** (oficial) | **93,5 %** | **90,1–92,8 %** | **~95,8 %** |
| **GLM-5.2 / 5.3** | *Open-weight* (~750B nodo) | ~95,4 % *(Vals AI)* | **62,1 %** (5.2) | **~86,0 %** | **91,7 %** | **99,2 %** (5.2) |
| **MiniMax-M2.5** | *Open-weight* (230B / 10B) | **80,2 %** *(Multi-SWE: 51,3 %)* | — | — | — | — |
| **Qwen3.6-35B-A3B / 3.8-27B** | *Open-weight* (**local 24 GB**) | **73,4 %** *(3.6-35B)* | **49,5 %** / **~61,7 %** | **86,8 %** *(3.8-27B)* | — | — |
| **Devstral 2 (123B) / Qwen3-Coder-Next** | *Open-weight* (**local 64–96 GB**) | **72,2 %** / **70,6–71,3 %** | **~44,3 %** *(Qwen3-CN)* | — | — | — |
| **gpt-oss-120b** | *Open-weight* (**local 80 GB**) | **62,4 %** *(high effort oficial)* | — | **~69,4 %** | **80,1 %** | **~92,5 %** (2025) |

**¿Por qué no debe decidirse una inversión de hardware usando SWE-bench Verified o agregadores genéricos?**

1. **Retirada oficial por defectos estructurales:** En febrero de 2026, OpenAI dejó de evaluar SWE-bench Verified ([*Why we no longer evaluate SWE-bench Verified*](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified)) tras demostrar contaminación de repositorios públicos y que **al menos el 59,4 % del 27,6 % de tareas más difíciles tenía tests defectuosos** que rechazaban parches válidos. En julio de 2026, una auditoría similar sobre SWE-bench Pro halló **~30 % de tareas rotas** (27,4 % automatizada / 34,1 % humana), forzando a Scale AI a lanzar **SWE-bench Pro V2** ([scaleapi/SWE-bench_Pro-os](https://github.com/scaleapi/SWE-bench_Pro-os), 642 tareas depuradas).
2. **Falacia del *harness* monolítico:** Con los mismos pesos, cambiar de *scaffold* (`mini-SWE-agent`, [SWE-agent](https://github.com/SWE-agent/SWE-agent), [OpenHands](https://github.com/All-Hands-AI/OpenHands), Claude Code) altera las puntuaciones entre **10 y 40+ puntos porcentuales** y el gasto de tokens hasta **40×** (p. ej., DeepSeek-V4-Pro marca 80,6 % en su tarjeta oficial frente a 96,4 % en pipelines extendidos).
3. **Brecha frente a productividad real (METR):** El ensayo controlado aleatorizado de [METR (julio 2025)](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/) con 16 desarrolladores veteranos en repositorios maduros halló que la IA **incrementó el tiempo real de tarea un 19 %** pese a que los ingenieros percibían ir un 20 % más rápido. Su actualización de febrero de 2026 quedó invalidada por sesgo de selección (negativa a trabajar sin IA en el grupo de control), dejando sin medición aleatoria limpia la productividad neta real de los agentes modernos.

---

## 💰 2. Coste Total de Propiedad (TCO): Hardware Local vs. APIs para 15 Desarrolladores (Ángulo 2)

*Todas las cifras están homogeneizadas al tipo de cambio oficial del Banco Central Europeo del 17 de diciembre de 2026 (**1 EUR = 1,0711 USD**, 1 USD ≈ **0,9336 EUR**), sin IVA deducible (criterio B2B), y verificadas aritméticamente mediante el script reproducible [modelo_tco_15_devs.py](calculos/modelo_tco_15_devs.py).*

### 2.1. Dimensionamiento físico para 15 desarrolladores concurrentes

Atender a un equipo de 15 desarrolladores con contextos de código de **32K–64K tokens** hace que la **KV-cache** iguale o supere el tamaño de los pesos. Con [vLLM](https://github.com/vllm-project/vllm) o [SGLang](https://github.com/sgl-project/sglang) y cuantización **FP8 de KV-cache**, el dimensionamiento realista mínimo es:

- **Modelos 32B densos (INT4):** ~18–20 GB pesos + 15–50 GB KV-cache → mínimo **1× GPU de 80–96 GB** (o 4× 24–32 GB).
- **Modelos 70B densos (INT4/INT8):** ~38–70 GB pesos + 35–100 GB KV-cache → mínimo **2× GPU de 96 GB** (192 GB) o **4× RTX 5090** (128 GB ajustado a 32K, sin ECC).
- **Modelos 235B MoE (INT4/FP8):** ~130–260 GB pesos + 30–180 GB KV-cache → **4× RTX PRO 6000 Blackwell (384 GB ECC)**.
- **Modelos 671B–750B MoE con MLA/DSA (INT4/FP8):** ~350–700 GB pesos + 30–60 GB KV-cache → **8× RTX PRO 6000 (768 GB)** o **8× H200 / MI300X (1.128–1.536 GB)**.

Hardware popular de escritorio queda descartado como servidor de equipo: **NVIDIA DGX Spark** (128 GB, **$6.950**, 273 GB/s) es monousuario y colapsa con pocos flujos concurrentes; **Apple Mac Studio M3 Ultra 512 GB** (lanzado a $9.499 y descatalogado por escasez de DRAM; sucesor M5 Ultra 512 GB >$22.000 / >€25.000) rinde bien con 1 usuario (~15–20 tok/s en 671B Q4), pero degrada fuertemente el *prefill* largo y la concurrencia por encima de 5–8 flujos simultáneos.

### 2.2. Costes ocultos del despliegue *on-premise* en España / UE (2026)

El CapEx de las GPUs representa solo una fracción del TCO real. A finales de 2026, además, la escasez de memoria GDDR7/HBM3e eleva el precio real de calle de tarjetas como la **RTX PRO 6000 Blackwell 96 GB** a **€15.500–€19.900** (frente a un MSRP base inicial de $8.565). Los costes recurrentes verificados en España/UE son:

- **Amortización:** **3 años** (horizonte prudente frente al ciclo generacional Hopper → Blackwell → Rubin sin cargas *batch* secundarias; 4 años en escenario optimista).
- **Electricidad empresarial (Eurostat `nrg_pc_205`, Banda IC sin IVA):** España **~€0,13/kWh** (2026-S1), media UE-27 **€0,1837/kWh** (2025-S2) / **~€0,180/kWh** (2026-S1); en CPD comercial de Madrid, coste efectivo **€0,15–€0,19/kWh** (~€170–€220/mes por kW 24/7 con PUE).
- **PUE y *colocation* en Madrid:** PUE de CPD Tier III entre **1,25 y 1,35** (sala de oficina: **1,45–1,60**). Rack 42U en Madrid: 4–10 kW entre **€1.200 y €2.500+/mes**; alta densidad IA (10–50 kW) **€3.000–€5.000+/mes**.
- **Soporte hardware OEM y licencias:** Garantía NBD/4h OEM del **10 %–15 % del CapEx/año**. Licencias opcionales **NVIDIA AI Enterprise**: **$4.500/GPU/año** (~€4.201/GPU/año, evitables usando stack 100 % OSS).
- **Ingeniería MLOps / DevOps en España (coste empresa):** Salario bruto senior €60k–€80k+ × ~1,31 de cotización empresarial = **€78.600–€98.250+/año** por 1,0 FTE. Operar servidores de inferencia, actualizar pesos/cuantizaciones, gateway, RBAC, parches CUDA y seguridad exige **0,25–0,50 FTE** sin alta disponibilidad (**€21.250–€47.500/año**; ~0,60 FTE para AMD ROCm). **Añadir alta disponibilidad física N+1 duplica el CapEx.**

#### Resumen del TCO anual *on-premise* (amortización 3 años, España/Madrid, sin HA N+1)

| Arquitectura *On-Premise* | CapEx aprox. | Amort. (3a) | Colocation / Energía | Soporte OEM | MLOps (FTE) | **TCO anual (OSS)** | **TCO 4 años (OSS)** | **€/dev/mes (3a)** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A. 4× RTX 5090** *(128 GB, oficina, sin ECC)* | €15.000 | €5.000 | €2.400 | €1.500 | €21.250 *(0,25)* | **€30.150** | €28.900 | **€168** |
| **B1. 4× RTX PRO 6000** *(384 GB ECC, colo)* | €79.360 | €26.453 | €18.000 | €9.523 | €29.750 *(0,35)* | **€83.727** *(€100,5k c/NVAIE)* | €77.113 | **€465** |
| **B2. 8× RTX PRO 6000** *(768 GB ECC, colo)* | €149.380 | €49.793 | €28.800 | €17.926 | €42.500 *(0,50)* | **€139.019** *(€172,6k c/NVAIE)* | €126.571 | **€772** |
| **C1. 8× AMD MI300X** *(1.536 GB, colo)* | €130.707 | €43.569 | €28.800 | €15.685 | €57.000 *(0,60)* | **€145.054** | €134.162 | **€806** |
| **C2. 8× H200 HGX** *(1.128 GB NVLink, colo)* | €345.440 | €115.147 | €42.000 | €41.453 | €47.500 *(0,50)* | **€246.099** *(€279,7k c/NVAIE)* | €217.313 | **€1.367** |

### 2.3. Modelado comparativo en 3 escenarios frente a APIs, planes y GPU cloud europea

Tarifas API vigentes verificadas en diciembre de 2026 (USD por 1M tokens, entrada / salida / lectura caché):
- **Anthropic** ([platform.claude.com/docs/pricing](https://platform.claude.com/docs/pricing)): **Claude Sonnet 5.5** ($2,00 / $10,00 / $0,10), **Claude Opus 5.5** ($4,00 / $20,00 / $0,20), **Claude Fable 5.2** ($8,00 / $40,00 / $0,20). Batch −50 %; residencia regional `inference_geo` +10 %.
- **OpenAI** ([platform.openai.com/docs/pricing](https://platform.openai.com/docs/pricing), [openai.com/api/pricing](https://openai.com/api/pricing)): **o3** ($2,00 / $8,00 / $0,50), **o4-mini** ($1,10 / $4,40 / $0,275), **GPT-6.2 Sol** ($2,00 / $10,00), **GPT-6.3 Astra** ($8–$10 / $40–$50). Tokens de razonamiento facturados a tarifa íntegra de salida.
- **Google** ([ai.google.dev/gemini-api/docs/pricing](https://ai.google.dev/gemini-api/docs/pricing)): **Gemini 2.5 Pro / 3.1 Pro** ($1,25–$2,00 / $10–$12), **Gemini 4 Hydrogen / Neon / Carbon** ($1,50–$4,00 / $7,50–$20,00).
- **Serverless *open-weight*** ([Fireworks AI](https://fireworks.ai/pricing), [Together AI](https://docs.together.ai/docs/pricing)): **Qwen3-Coder-480B-A35B** ($0,45 / $1,80), **DeepSeek-R1** ($0,55–$3,00 / $2,19–$7,00).

**Supuestos por desarrollador y mes (180 dev-meses/año):**
- **Escenario 1 (Moderado — IDE, chat, revisión PR):** 30M entrada (80 % *cache read*, 10 % *cache write*, 10 % *uncached*) + 1,5M salida.
- **Escenario 2 (Intensivo — programación diaria + ediciones multiarchivo):** 150M entrada (90 % *cache read*, 4 % *cache write*, 6 % *uncached*) + 10M salida (incl. razonamiento).
- **Escenario 3 (Agéntico pesado — bucles autónomos continuos, multiagente):** 450M entrada (92 % *cache read*, 3 % *cache write*, 5 % *uncached*) + 30M salida (60–75 % razonamiento).

| Alternativa (15 desarrolladores, EUR/año) | Escenario 1: Moderado | Escenario 2: Intensivo | Escenario 3: Agéntico | Clase de modelo / Operación |
| :--- | :---: | :---: | :---: | :--- |
| **Planes por asiento** *(Copilot Ent. / Cursor Super / Cursor Ultra)* | **€6.554** *(Copilot Ent.)* | **€16.805** *(Cursor Super / Claude Prem.)* | **€33.610** *(Cursor Ultra, sujeto a cuotas)* | Frontier comercial con topes semanales |
| **API Claude Sonnet 5.5** *(con prompt caching)* | **€5.193** *(€29/d/m)* | **€24.620** *(€137/d/m)* | **€70.607** *(€392/d/m)* | Frontier equilibrado, sin operar infra |
| **API Mix 50 % Sonnet 5.5 / 50 % Opus 5.5** | **€7.789** *(€43/d/m)* | **€36.929** *(€205/d/m)* | **€105.910** *(€588/d/m)* | Frontier máximo razonamiento |
| **API OpenAI o3** *(con caché −75 %)* | **€6.050** *(€34/d/m)* | **€29.829** *(€166/d/m)* | **€87.219** *(€485/d/m)* | Razonamiento profundo OpenAI |
| **API Serverless Open-Weight** *(Fireworks Qwen3-Coder-480B)* | **€1.815** *(€10/d/m)* | **€9.264** *(€51/d/m)* | **€27.451** *(€153/d/m)* | 480B MoE sin CapEx ni MLOps |
| **GPU Dedicada UE horario laboral** *(2× H100 PCIe [OVHcloud](https://www.ovhcloud.com/en/public-cloud/prices/), 220 h/m + 0,25 FTE)* | €36.562 | €36.562 | **€36.562** *(€203/d/m)* | 160 GB VRAM UE sin CLOUD Act |
| **GPU Dedicada horario laboral** *(4× RTX PRO 6000 [RunPod](https://www.runpod.io/pricing), 220 h/m + 0,25 FTE)* | €47.771 | €47.771 | **€47.771** *(€265/d/m)* | 384 GB VRAM (70B FP8 / 235B MoE) |
| **GPU Dedicada UE 24/7** *(2× Hetzner GEX131 96 GB + 0,25 FTE)* | €57.226 | €57.226 | **€57.226** *(€318/d/m)* | 192 GB VRAM Alemania/Finlandia |
| **On-Premise A: 4× RTX 5090** *(oficina, 3a, sin ECC)* | €30.150 | €30.150 | **€30.150** *(€168/d/m)* | Solo 32B–70B INT4, sin HA ni soporte DC |
| **On-Premise B1: 4× RTX PRO 6000** *(colo, 3a, OSS)* | €83.727 | €83.727 | **€83.727** *(€465/d/m)* | 384 GB ECC (70B FP8 / 235B MoE) |
| **On-Premise B2: 8× RTX PRO 6000** *(colo, 3a, OSS)* | €139.019 | €139.019 | **€139.019** *(€772/d/m)* | 768 GB ECC (671B MoE FP8/FP4) |
| **On-Premise C2: 8× H200 HGX** *(colo, 3a, OSS)* | €246.099 | €246.099 | **€246.099** *(€1.367/d/m)* | 1.128 GB HBM3e NVLink (sobredimensionado) |

**Lectura económica clave (punto de equilibrio y coste de oportunidad):**
- **Por qué pierde el *on-premise* para 15 devs:** Un equipo de oficina utiliza las GPUs solo ~24–30 % de las 168 horas semanales (70 % ociosas). Frente a un gasto agéntico pesado de €600/dev/mes, el punto de equilibrio se alcanza a partir de **~12 devs** para B1 (sacrificando acceso a modelos frontera), **~19 devs** para B2 (768 GB) y **~34 devs** para 8× H200. En VPC privada de hiperescaladores ([AWS Bedrock](https://aws.amazon.com/bedrock/pricing/), [Azure OpenAI](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/), [Vertex AI](https://cloud.google.com/vertex-ai/pricing)), el *Provisioned Throughput* 24/7 resulta también antieconómico para 15 personas; conviene pago por token.
- **Coste de oportunidad salarial:** Un equipo de 15 ingenieros en España/UE supone **€1,1M–€1,4M/año** en coste empresa. Si un modelo local más pequeño reduce la productividad neta apenas un **3 %–5 %**, la pérdida económica oculta (**€35.000–€70.000/año**) anula cualquier ahorro de infraestructura.

---

## 🛡️ 3. Privacidad, Cumplimiento Normativo Europeo (RGPD / AI Act) y Despliegue On-Premise (Ángulo 3)

### 3.1. RGPD (Reglamento (UE) 2016/679): código fuente, PII oculta y transferencias internacionales

Tanto la **CNIL** ([*AI How-to Sheets*](https://www.cnil.fr/en/ai-how-to-sheets)) como la **AEPD** ([*Tratamientos con IA*](https://www.aepd.es/es/areas-de-actuacion/innovacion-y-tecnologia/tratamientos-que-incluyen-inteligencia-artificial-ia)) recuerdan que los repositorios de ingeniería rara vez están libres de datos personales: *fixtures* de pruebas, *logs* y *stack traces* con IPs/IDs de usuario, tickets de soporte y mensajes de *commit* arrastran PII, además de credenciales y secretos corporativos.

- **Obligaciones base ([CELEX `32016R0679`](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679)):** Consumir APIs comerciales exige actuar con DPA vinculante de **encargado del tratamiento (Art. 28)**, prohibición contractual de reentrenamiento, control de subencargados, **minimización y privacidad por defecto (Arts. 5(1)(c) y 25)** y **EIPD/DPIA (Art. 35)** cuando haya acceso a datos reales o medición automatizada de productividad laboral. La inferencia local elimina la comunicación a terceros y las transferencias internacionales (Capítulo V), pero **no exime** del cumplimiento interno del RGPD.
- **Dictamen 28/2024 del EDPB ([edpb.europa.eu](https://www.edpb.europa.eu/our-work-tools/documents/opinions-board/2024/opinion-282024-certain-data-protection-aspects_en)):** Rechaza presumir que un modelo entrenado con datos personales sea anónimo (*principio del eslabón más débil*) y establece que un entrenamiento ilícito puede contaminar (*taint*) el despliegue posterior si el modelo no es verdaderamente anónimo, imponiendo diligencia debida sobre la cadena de suministro tanto en modelos propietarios como *open-weight*.
- **EU-US Data Privacy Framework (DPF) y US CLOUD Act en 2026:**
  - La Decisión (UE) 2023/1795 ([CELEX `32023D1795`](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023D1795)) **sigue vigente** en diciembre de 2026 tras desestimar el Tribunal General el recurso en ***Latombe c. Comisión*** (**Asunto T-553/23**, 3 de septiembre de 2025, [InfoCuria](https://curia.europa.eu/juris/liste.jsf?num=T-553/23)). No obstante, está pendiente el recurso de casación ante el TJUE (**Asunto C-703/25 P**) y persiste el riesgo «Schrems III».
  - **Residencia UE ≠ soberanía jurídica:** El **US CLOUD Act** obliga a matrices estadounidenses a entregar datos bajo su control incluso si residen físicamente en Europa, en conflicto directo con el **Art. 48 RGPD**. El 10 de junio de 2025, el Director de Asuntos Jurídicos de Microsoft Francia declaró bajo juramento ante el [Senado francés](https://www.senat.fr/compte-rendu-commissions/20250602/ce_commande.html#toc3) que **no podía garantizar** que los datos alojados en centros de datos europeos no fueran entregados a autoridades de EE. UU. ante una orden vinculante.

#### Garantías reales de ZDR y residencia UE en proveedores cloud (diciembre 2026)

| Proveedor | No entrenamiento (API/Ent.) | Retención por defecto (*abuse*) | Zero Data Retention (ZDR) | Residencia de datos UE | Matices críticos verificados |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Anthropic** ([Terms](https://www.anthropic.com/legal/commercial-terms), [ZDR](https://platform.claude.com/docs/en/manage-claude/api-and-data-retention)) | Sí | 30 días (hasta 2 años si marcado) | Solo bajo acuerdo ZDR aprobado | **No nativa en API directa** (`us`/`global`); requiere **Bedrock** o **Vertex AI** para UE | Conserva resultados de clasificadores de seguridad; modelos nuevos pueden quedar excluidos temporalmente. |
| **OpenAI** ([Privacy](https://openai.com/enterprise-privacy/), [EU Residency](https://developers.openai.com/api/docs/guides/data-residency)) | Sí | Hasta 30 días | Previa aprobación comercial | **Sí** en proyectos nuevos (`eu.api.openai.com`, no migrable retroactivamente) | *Private Safety Processing* sin revisión humana; métricas de cuenta/facturación siguen siendo globales. |
| **Azure OpenAI / Foundry** ([Docs](https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy)) | Sí | Hasta 30 días (revisores en EEE) | Exención *Modified Abuse Monitoring* aprobada | **Sí** (despliegues regionales y *EU Data Zone*) | Filtros automatizados en tiempo real siguen activos; sujeto a matriz EE. UU. (CLOUD Act). |
| **AWS Bedrock** ([Docs](https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html)) | Sí (*zero-operator*) | Sin retención por defecto | Control granular modo `none` vía SCPs | **Sí** (regiones UE y perfiles CRIS geográficos UE) | Los perfiles CRIS *Global* rompen residencia UE; modelos terceros concretos pueden exigir revisión. |
| **Google Vertex AI** ([Docs](https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance)) | Sí | Marcados hasta 90 días | Desactivando caché implícita + exención *abuse logging* | **Sí** (región/multirregión `eu`) | El endpoint `"global"` invalida la residencia UE; modelos socios pueden imponer registro obligatorio. |

### 3.2. Reglamento de IA de la UE (AI Act 2024/1689) y reforma «Digital Omnibus on AI» (2026/1744)

El marco original del **Reglamento (UE) 2024/1689** ([CELEX `32024R1689`](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689)) fue modificado en julio de 2026 por el **Reglamento (UE) 2026/1744 («Digital Omnibus on AI»)**, publicado en el DOUE el 24 de julio de 2026 y en vigor desde el 27 de julio de 2026 (CELEX `32026R1744`, [EUR-Lex](https://eur-lex.europa.eu)), que sustituyó las propuestas condicionales *stop-the-clock* por fechas cerradas escalonadas:

| Fecha | Estado y obligaciones aplicables (post-Omnibus 2026/1744) |
| :--- | :--- |
| **2 feb 2025** | Aplicables **prácticas prohibidas (Art. 5)** y **alfabetización en IA (Art. 4)** (reformulado en julio 2026 como obligación de medios razonables, no de resultado individual garantizado). |
| **2 ago 2025** | Aplicables obligaciones de **modelos GPAI (Capítulo V)** y entrada operativa del [Código de Buenas Prácticas GPAI](https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai) (firmado por OpenAI, Anthropic, Google, Microsoft, Mistral AI, Amazon, IBM y Cohere; parcial xAI; **no firmado por Meta**). |
| **2 ago 2026** | **No aplazada:** aplicables las **obligaciones de transparencia (Art. 50)** y poderes plenos de ejecución y sanción sobre modelos GPAI. |
| **2 dic 2026** | Fin de transitoria de marcado legible por máquina en generadores *legacy* + nuevas prohibiciones Art. 5 (*deepfakes* íntimos no consentidos y CSAM). |
| **2 dic 2027** | **Aplazada desde ago 2026:** sistemas de **alto riesgo autónomos (Anexo III)** (RRHH, crédito, biometría, infraestructuras críticas). |
| **2 ago 2028** | **Aplazada desde ago 2027:** sistemas de **alto riesgo integrados en productos regulados (Anexo I)**. |

**Impacto directo en equipos de ingeniería de software:**
- ***Deployer* vs. *Provider* (Art. 25 y [Directrices GPAI de la Comisión](https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models)):** Usar un LLM (local o cloud) para programar, hacer *code review* o RAG interno sitúa al equipo como **responsable del despliegue (*deployer*)** sin alto riesgo. Sin embargo, pasa a ser **proveedor (*provider*)** si cambia la finalidad hacia un caso de uso del Anexo III (Art. 25(1)(c)) incluso sin tocar los pesos, o si realiza un *fine-tuning* masivo que supere el umbral orientativo de la Comisión de **un tercio ($\frac{1}{3}$) del cómputo de entrenamiento original** del modelo base (los ajustes LoRA/PEFT convencionales no transfieren el rol de proveedor GPAI).
- **Exención parcial *open-source* (Art. 53(2), Considerandos 102–104):** Incluso los modelos verdaderamente abiertos **nunca** quedan exentos de cumplir la política de derechos de autor/TDM de la UE (Art. 53(1)(c)) ni de publicar el resumen de datos de entrenamiento (Art. 53(1)(d)). Además, la exención desaparece si el modelo alcanza **riesgo sistémico ($\ge 10^{25}$ FLOPs)**, se monetiza (Considerando 103) o emplea licencias restrictivas no conformes con la [Open Source AI Definition (OSAID)](https://opensource.org/osaid) (riesgo jurídico en licencias comunitarias con topes MAU como Llama frente a MIT/Apache 2.0).
- **Brecha de indemnización de propiedad intelectual (*indemnification gap*):** Google Vertex AI ([términos](https://cloud.google.com/terms/generative-ai-indemnified-services)), Microsoft Azure (CCC), OpenAI (*Copyright Shield*, [Business Terms](https://openai.com/policies/business-terms/)), Anthropic ([Commercial Terms](https://www.anthropic.com/legal/commercial-terms)) y AWS Bedrock ([Sección 50.10](https://aws.amazon.com/service-terms/), solo modelos Amazon Nova/Titan) ofrecen indemnización de copyright en planes comerciales. **Ningún proveedor de modelos *open-weight* autoalojados ofrece indemnización de IP**: la empresa asume el 100 % del riesgo por regurgitación de código propietario o GPL/AGPL.

### 3.3. Arquitectura soberana *on-premise* y seguridad de la cadena de suministro *open-weight*

Un despliegue soberano robusto en 2026 separa el plano de inferencia ([vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang) o [llama.cpp](https://github.com/ggml-org/llama.cpp)), un *AI Gateway* centralizado ([LiteLLM](https://github.com/BerriAI/litellm)), identidad corporativa SSO/OIDC/RBAC ([Keycloak](https://github.com/keycloak/keycloak) o [Authentik](https://github.com/goauthentik/authentik)), filtros DLP y guardrails locales ([NVIDIA NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails)), auditoría SIEM sin registrar prompts en texto plano y registro de contenedores *air-gapped* ([Harbor](https://github.com/goharbor/harbor) + [Trivy](https://github.com/aquasecurity/trivy)).

Autoalojar pesos abiertos introduce **tres superficies de ataque críticas** verificadas en 2025–2026:
1. **Cadena de suministro de pesos:** Es obligatorio exigir exclusivamente formato [safetensors](https://github.com/huggingface/safetensors) (nunca `.bin`/`.pkl` con `pickle`) y *commit pinning*. Aun con `trust_remote_code=False`, en 2026 se divulgó la vulnerabilidad crítica **`CVE-2026-4372`** en Hugging Face `transformers < 5.3.0` (RCE silenciosa mediante el campo `_attn_implementation_internal` en `config.json`).
2. **Servidores de inferencia (patrón «ShadowMQ»):** Sockets ZeroMQ sin autenticación deserializando mensajes con `pickle.loads()` provocaron vulnerabilidades críticas de RCE en 2025–2026, destacando **`CVE-2026-3059`** en SGLang (`<= 0.5.9`, CVSS 9.8, parcheada en `0.5.10`) y vectores similares en despliegues multinodo de vLLM, lo que exige aislamiento estricto de red entre nodos GPU.
3. ***Prompt injection* en agentes y *abliteration*:** Conforme al [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) (**LLM01** y **LLM03**), un `README.md` o comentario malicioso puede secuestrar agentes locales con acceso a shell/git; además, técnicas de *abliteration* eliminan en días las salvaguardas intrínsecas de los pesos abiertos. Se requieren *sandboxes* efímeros sin salida a red (*Zero-Trust Agent Harnesses*) y aprobaciones deterministas externas.

---

## ⚙️ 4. Limitaciones Técnicas en Contexto Largo, Cuantización y Uso de Herramientas (Ángulo 4)

### 4.1. Contexto largo: brecha entre ventana anunciada y ventana efectiva (*Context Rot*)

Superar pruebas simples de *Needle in a Haystack* (NIAH) no implica razonamiento fiable sobre un repositorio completo. La evidencia empírica primaria de 2024–2026 demuestra una degradación pronunciada:

- **Chroma — [*Context Rot* (julio 2025)](https://trychroma.com/research/context-rot):** Evaluando 18 modelos frontera, la precisión cae de forma no lineal (20–50+ pp más allá de 100K tokens), agravada por distractores semánticamente parecidos —exactamente lo que abunda en un repositorio con múltiples servicios, versiones o pruebas similares.
- **RULER ([arXiv:2404.06654](https://arxiv.org/abs/2404.06654)) y NoLiMa ([arXiv:2502.05167](https://arxiv.org/abs/2502.05167), ICML 2025):** Al eliminar coincidencias léxicas literales, la precisión se desploma antes de 32K (p. ej., Llama 3.3 70B cae de 97,3 % a 42,7 % a 32K; GPT-4o de 99,3 % a 69,7 % a 32K y 56,0 % a 128K), reduciendo el contexto *efectivo* (≥85 % de la base) a **2K–8K tokens** en tareas no literales.
- **LongBench v2 ([arXiv:2412.15204](https://arxiv.org/abs/2412.15204)), RepoBench ([arXiv:2306.03091](https://arxiv.org/abs/2306.03091)), OpenAI [MRCR](https://huggingface.co/datasets/openai/mrcr) y [GraphWalks](https://huggingface.co/datasets/openai/graphwalks):** Confirman que el razonamiento en tiempo de inferencia mejora la comprensión de repositorios, pero la recuperación multi-aguja y el rastreo multi-salto siguen degradándose notablemente en la franja de 256K–1M tokens incluso en modelos frontera.

#### El muro físico local: KV-cache, *prefix caching* y *thinking tokens*

| Modelo / Arquitectura | KV-cache por usuario a 128K (BF16 / FP8) | **15 desarrolladores concurrentes a 128K (BF16 / FP8)** |
| :--- | :---: | :---: |
| **Qwen 32B** (GQA, 64 capas) | 16,0 GB / 8,0 GB | **240 GB** / **120 GB** *solo en KV-cache* |
| **Llama 70B** (GQA, 80 capas) | 20,0 GB / 10,0 GB | **300 GB** / **150 GB** *solo en KV-cache* |
| **DeepSeek-V3/R1** (671B MoE, **MLA** — −93,3 % KV) | ~8,9 GB / ~4,5 GB | **~133,5 GB** / **~67,5 GB** *(más pesos multi-GPU)* |

- **Soluciones arquitectónicas y sus límites:** *Multi-head Latent Attention* (MLA, [arXiv:2405.04434](https://arxiv.org/abs/2405.04434)), *DeepSeek Sparse Attention* ([arXiv:2512.02556](https://arxiv.org/abs/2512.02556)), atención híbrida *Gated DeltaNet* ([Qwen3](https://arxiv.org/abs/2505.09388)), escalado YaRN ([arXiv:2309.00071](https://arxiv.org/abs/2309.00071)) y *prefix caching* en [vLLM](https://github.com/vllm-project/vllm) ([arXiv:2309.06180](https://arxiv.org/abs/2309.06180)) y [SGLang](https://github.com/sgl-project/sglang) (*RadixAttention*, [arXiv:2312.07104](https://arxiv.org/abs/2312.07104)) alivian masivamente prefijos compartidos (60–80 % de solapamiento). Sin embargo, cuando 15 desarrolladores trabajan en **ramas o repositorios distintos**, se produce desalojo prematuro (*cache thrashing* LRU), disparando el TTFT.
- **Riesgos en cuantización de KV-cache:** Técnicas agresivas como KIVI ([arXiv:2402.02750](https://arxiv.org/abs/2402.02750)) o KVQuant ([arXiv:2401.18079](https://arxiv.org/abs/2401.18079)) degradan la recuperación multi-clave; además, kernels iniciales de FlashAttention-3 con KV-cache FP8 en NVIDIA Hopper sufrieron un colapso documentado en NIAH a 128K (del 91 % al 13 %) por pérdida de precisión de acumulación FP8, requiriendo acumulación FP32 en dos niveles.
- **Efecto multiplicador de los *thinking tokens*:** El *overthinking* documentado en modelos de razonamiento ([arXiv:2412.21187](https://arxiv.org/abs/2412.21187)) consume contexto y multiplica por **3×–5×** la latencia *memory-bandwidth-bound* en GPUs locales.

### 4.2. Impacto empírico de la cuantización en razonamiento y código

La literatura de 2025–2026 demuestra que los modelos de razonamiento son más sensibles a la cuantización que los modelos de chat tradicionales:

1. **FP8 y W4A16 (AWQ/GPTQ) frente a W4A4 / ≤3-bit:** [*Quantization Hurts Reasoning?* (COLM 2025, arXiv:2504.04823)](https://arxiv.org/abs/2504.04823) demuestra que FP8 y W4A16 bien calibrados son casi sin pérdidas en modelos ≥14B–32B/70B, mientras que W4A4, ≤3-bit o modelos pequeños (1,5B–8B) desploman AIME y LiveCodeBench por propagación temprana de errores (*error cascading*, [arXiv:2501.03035](https://arxiv.org/abs/2501.03035)).
2. **Sobre-razonamiento inducido por cuantización (Meta, junio 2026):** [*Quantized Reasoning Models Think They Need to Think Longer, but They Do Not* (arXiv:2606.00206)](https://arxiv.org/abs/2606.00206) revela que el PTQ agresivo multiplica la longitud de CoT hasta **4×–5×** (anulando la aceleración esperada) y que en **hasta el 52 % de los fallos** el modelo ya había alcanzado la respuesta correcta antes de entrar en bucles de duda (*«wait»*, *«but»*, *«alternatively»*).
3. **Formatos FP4 (NVFP4 / MXFP4) y MoE:** El PTQ ingenuo a 4-bit flotante degrada razonamiento complejo un **10–15 %**, exigiendo rotaciones Hadamard (*MR-GPTQ*, [arXiv:2509.23202](https://arxiv.org/abs/2509.23202)), escalado adaptativo (*Four Over Six*, [arXiv:2512.02010](https://arxiv.org/abs/2512.02010)) o *Trace-Aligned QAT* (*ReQAT*, [arXiv:2606.15682](https://arxiv.org/abs/2606.15682)). En modelos MoE, la cuantización uniforme sub-4-bit daña desproporcionadamente a los expertos especializados en código y matemáticas (*MiLo*, [arXiv:2504.02658](https://arxiv.org/abs/2504.02658)).
4. **Jerarquía de vulnerabilidad:** Se degrada primero el **razonamiento lógico multi-paso y la fidelidad de argumentos**, después la **sintaxis exacta de parches/sangrías**, y por último el **esqueleto estructural JSON** (que puede ser sintácticamente válido pero contener argumentos alucinados).

### 4.3. Uso de herramientas (*Tool Calling*), MCP y fragilidad en agentes multi-turno

- **Benchmarks de herramientas y MCP:** En el [Berkeley Function Calling Leaderboard (BFCL v4)](https://gorilla.cs.berkeley.edu/leaderboard.html) hay casi paridad en *single-turn*, pero los propietarios conservan una ventaja de **~3–8+ pp** en el compuesto agéntico/multi-turno. En $\tau$-bench ([arXiv:2406.12045](https://arxiv.org/abs/2406.12045)) y $\tau^2$-Bench ([arXiv:2506.07982](https://arxiv.org/abs/2506.07982)) mejora la convergencia con RL agéntico, pero la consistencia estricta $\text{pass}^k$ sigue exponiendo fragilidad. En ecosistemas reales de **Model Context Protocol (MCP)** —**MCP-Universe** ([arXiv:2508.14704](https://arxiv.org/abs/2508.14704)), **LiveMCPBench** ([arXiv:2508.01780](https://arxiv.org/abs/2508.01780)) y **MCPMark** ([arXiv:2509.24002](https://arxiv.org/abs/2509.24002))— casi la mitad de los fallos se deben a no seleccionar la herramienta correcta entre decenas de servidores MCP.
- **Cuatro modos de fallo recurrentes en agentes locales:**
  1. **Amnesia de hipótesis en *interleaved thinking*:** Si el proxy OpenAI-compatible descarta `reasoning_content` entre llamadas dentro de un mismo turno agéntico, el modelo repite indefinidamente búsquedas y tests fallidos (documentado en [DeepSeek-V3.2](https://arxiv.org/abs/2512.02556)).
  2. **Fricción de *parsers* locales:** Cada familia *open-weight* usa delimitadores distintos; una mala configuración de `--tool-call-parser` / `--reasoning-parser` en vLLM o SGLang rompe el bucle del agente.
  3. **Corrupción mecánica de ediciones `diff` / `SEARCH-REPLACE`:** Mientras propietarios frontera alcanzan un 90–99 % de cumplimiento en bloques de edición ([Aider](https://github.com/Aider-AI/aider), [SWE-bench Pro](https://arxiv.org/abs/2509.16941)), los modelos locales medianos fallan frecuentemente por sangrías o líneas truncadas, obligando a [Cline](https://github.com/cline/cline) u [OpenHands](https://github.com/All-Hands-AI/OpenHands) a reescrituras completas más lentas y costosas.
  4. ***Lucky Passes* y fabricación silenciosa:** Estudios de noviembre de 2026 —**AgentLens** ([arXiv:2611.12130](https://arxiv.org/abs/2611.12130)) y [*When Tools Fail, Agents Fabricate*](https://arxiv.org/abs/2611.15421)— documentan que, ante errores de compilación o fallos de herramientas, los agentes tienden a reintentar a ciegas o a fabricar verificaciones en lugar de retroceder sistemáticamente.
- **Decodificación restringida (*Constrained Decoding*):** [*Let Me Speak Freely?* (EMNLP 2024, arXiv:2408.02442)](https://arxiv.org/abs/2408.02442) demostró que forzar JSON desde el primer token degrada el razonamiento. Gracias a [XGrammar](https://github.com/mlc-ai/xgrammar) ([arXiv:2411.15100](https://arxiv.org/abs/2411.15100)) y a **CRANE** ([ICML 2025, arXiv:2502.09061](https://arxiv.org/abs/2502.09061); versión para agentes de código mayo 2026, [arXiv:2605.14084](https://arxiv.org/abs/2605.14084)), el consenso operativo en 2026 es **desacoplar siempre el razonamiento libre (`<think>`) de la fase restringida por gramática (invocación de herramienta / JSON final)**.

---

## 🧭 5. Síntesis Transversal y Matriz de Decisión para un Equipo de 15 Desarrolladores en la UE

Al cruzar los cuatro ángulos emerge una realidad coherente: **ningún eje aislado justifica la misma arquitectura para todos los equipos**, pero la intersección de TCO, calidad agéntica, limitaciones técnicas y marco jurídico delimita cuatro perfiles claros:

| Perfil del equipo (15 devs en la UE) | Arquitectura recomendada en 2026 | Estimación anual (EUR) | Razón determinante |
| :--- | :--- | :---: | :--- |
| **1. Empresa SaaS / Producto estándar** *(sin requisito anti-CLOUD Act)* | **Cloud propietario en región UE con ZDR + DPA** (AWS Bedrock / Vertex AI / Azure Foundry UE o planes Enterprise) + filtrado local de secretos | **€16.800 – €45.000** *(intensivo)* | Máxima capacidad agéntica (FrontierCode 2.0 / TB 4.1), indemnización de copyright, 0 FTE MLOps y 2,5×–6× más barato que *on-premise*. |
| **2. Equipo agéntico intensivo optimizado en coste** *(híbrido)* | **Mix híbrido:** API propietario UE (tareas arquitectónicas/difíciles) + **serverless *open-weight*** (Fireworks/Together) o **2× H100 OVHcloud UE horario laboral** para autocompletado y tareas masivas | **€35.000 – €65.000** | Reduce 40–60 % el gasto en bucles agénticos sin inmovilizar CapEx ni sufrir obsolescencia de 3 años. |
| **3. Sector regulado con soberanía estricta** *(banca, sanidad, AAPP sin exposición CLOUD Act)* | **GPU dedicada en proveedor europeo** (OVHcloud horario laboral o 2–4× Hetzner GEX131 en Alemania/Finlandia) + [SGLang](https://github.com/sgl-project/sglang)/[vLLM](https://github.com/vllm-project/vllm) + [LiteLLM](https://github.com/BerriAI/litellm) + modelos Apache 2.0/MIT (Qwen3-Coder / Devstral 2 / MiniMax-M2.5 / GLM-5) | **€36.500 – €80.000** | Elimina exposición al US CLOUD Act y riesgo `C-703/25 P` sin CapEx rígido; exige asumir 0,25–0,40 FTE MLOps y controles SCA por ausencia de indemnización IP. |
| **4. Defensa, aeroespacial o secreto industrial *air-gapped*** | **On-Premise dedicado:** **4× RTX PRO 6000 (384 GB)** para 70B FP8/235B MoE o **8× RTX PRO 6000 (768 GB)** para 671B–750B MoE + [Keycloak](https://github.com/keycloak/keycloak) + [Harbor](https://github.com/goharbor/harbor)/[Trivy](https://github.com/aquasecurity/trivy) + [safetensors](https://github.com/huggingface/safetensors) + *sandboxes* efímeros | **€83.700 – €139.000+** *(sin HA N+1)* | Única opción compatible con aislamiento físico total; el sobreprecio y la brecha agéntica son el coste explícito de la seguridad. |

---

## ❓ 6. Mapa Consolidado de Datos sin Consenso y Cuestiones Abiertas en 2026

El rigor técnico exige distinguir lo que hoy está empíricamente probado de aquello donde persiste divergencia real en la literatura, el mercado o la regulación:

| Ángulo | Cuestión sin consenso o sin resolver | Evidencia en tensión / Estado actual (dic 2026) |
| :--- | :--- | :--- |
| **1. Benchmarks** | **¿Qué explica la brecha de 23–30 pp en benchmarks privados (FrontierCode 2.0 / AA v5)?** | Incertidumbre sobre qué peso corresponde a sobreajuste/contaminación en *open-weight* frente al co-diseño propietario entre pesos y *harness* (Claude Code / Codex / Antigravity CLI). |
| **1. Benchmarks** | **Validez predictiva de SWE-bench Pro V2 y ganancia neta real de productividad** | Tras la retirada de SWE-bench Verified (feb 2026) y el ~30 % de tareas rotas en Pro (jul 2026), falta consenso sobre una métrica definitiva; el seguimiento 2026 del RCT de METR quedó invalidado por sesgo de selección. |
| **2. TCO** | **«LLMflation» (~50× caída anual a calidad fija) vs. paradoja de Jevons agéntica** | [Epoch AI](https://epoch.ai/data-insights/llm-inference-price-trends) documenta caídas rápidas del precio unitario por token, lo que castiga inmovilizar CapEx 3–4 años; pero el consumo agéntico multi-turno puede empujar al alza la factura absoluta. |
| **2. TCO** | **Esfuerzo real de MLOps, concurrencia multiagente y volatilidad de precios GPU** | Estimaciones de fabricantes (0,05–0,10 FTE) chocan con realidad operativa (0,25–0,60 FTE); escasez de GDDR7/HBM3e eleva precios +80–120 % sobre MSRP; falta coeficiente consensuado para el coste de oportunidad salarial. |
| **3. Normativa UE** | **Supervivencia del EU-US DPF ante el TJUE («Schrems III»)** | Vigente tras *Latombe* (`T-553/23`), pero pendiente de casación (**Asunto C-703/25 P**) y expuesto a cambios unilaterales de la EO 14086 en EE. UU. |
| **3. Normativa UE** | **Frontera *open-weight* vs. *open-source* (Art. 53(2) AI Act) y «modificación sustancial» (Art. 25)** | Sin jurisprudencia firme sobre si licencias comunitarias con topes MAU (Llama/Qwen) pierden la exención frente a OSAID, ni sobre cómo evaluar acumulativamente cadenas LoRA, destilación o agentes RAG respecto al umbral indicativo de 1/3 de cómputo. |
| **3. Normativa UE** | **Eficacia de «nubes soberanas» de hiperescaladores EE. UU. y responsabilidad por regurgitación** | Sin consenso entre autoridades europeas sobre si BYOK/HYOK neutraliza el US CLOUD Act; vacío jurisprudencial sobre carga de la prueba en código copyleft/propietario generado por modelos *open-weight* (y diligencia debida del Dictamen 28/2024 EDPB). |
| **4. Límites técnicos** | **Contexto largo (1M+) frente a búsqueda agéntica / RAG en repositorios** | No existe equilibrio óptimo universal entre precargar grandes bloques cacheados (riesgo de *Context Rot*) y buscar iterativamente (riesgo de latencia y bucles). |
| **4. Límites técnicos** | **¿Cerrará el RL agéntico la brecha en modelos locales de 30B–70B y en cuantización FP4?** | El RL dispara resultados en MoE >300B, pero en 30B–70B sigue abierto si generaliza o genera *Lucky Passes* ([arXiv:2611.12130](https://arxiv.org/abs/2611.12130)); falta evaluación estandarizada de agentes de >30 pasos bajo NVFP4/MXFP4 + KV-cache cuantizada. |

---

## 📚 7. Referencias Primarias Verificadas

### Ángulo 1 — Benchmarks y productividad
- Terminal-Bench 4.1 (Stanford / Harbor / Laude Institute): https://www.tbench.ai/
- Cognition — FrontierCode 2.0 (oct 2026): https://cognition.com/blog/frontier-code-2.0
- Artificial Analysis Intelligence Index v5: https://artificialanalysis.ai/
- SWE-bench oficial: https://www.swebench.com
- Scale AI — SWE-bench Pro Leaderboard y repositorio V2: https://scale.com/leaderboard/swe_bench_pro_public | https://github.com/scaleapi/SWE-bench_Pro-os
- OpenAI — *Why we no longer evaluate SWE-bench Verified* (feb 2026): https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified
- LiveCodeBench: https://livecodebench.github.io/
- Aider Polyglot Leaderboard: https://aider.chat/docs/leaderboards/
- METR — RCT de productividad en desarrolladores (jul 2025): https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/
- Model cards Hugging Face: [`moonshotai/Kimi-K3.1-Pro`](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), [`deepseek-ai/DeepSeek-V4-Pro`](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro), [`deepseek-ai/DeepSeek-V4.1-Flash`](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash), [`mistralai/Mistral-Large-4-1T-A52B`](https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B), [`zai-org/GLM-5`](https://huggingface.co/zai-org/GLM-5), [`MiniMaxAI/MiniMax-M2.5`](https://huggingface.co/MiniMaxAI/MiniMax-M2.5), [`mistralai/Devstral-2-123B-Instruct-2512`](https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512), [`openai/gpt-oss-120b`](https://huggingface.co/openai/gpt-oss-120b), [`Qwen/Qwen3-Coder-Next`](https://huggingface.co/Qwen/Qwen3-Coder-Next).

### Ángulo 2 — TCO, tarifas API y cloud europeo
- Anthropic API Pricing: https://platform.claude.com/docs/pricing
- OpenAI API Pricing: https://platform.openai.com/docs/pricing | https://openai.com/api/pricing
- Google Gemini API & Vertex AI Pricing: https://ai.google.dev/gemini-api/docs/pricing | https://cloud.google.com/vertex-ai/pricing
- AWS Bedrock Pricing: https://aws.amazon.com/bedrock/pricing/
- Microsoft Azure OpenAI Pricing: https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/
- OVHcloud Public Cloud Prices (UE): https://www.ovhcloud.com/en/public-cloud/prices/
- Neoclouds y serverless *open-weight*: https://www.runpod.io/pricing | https://lambda.com/pricing | https://docs.together.ai/docs/pricing | https://fireworks.ai/pricing
- Tendencias de precios de inferencia («LLMflation»): Epoch AI (https://epoch.ai/data-insights/llm-inference-price-trends), [arXiv:2511.23351](https://arxiv.org/abs/2511.23351), [arXiv:2611.01859](https://arxiv.org/abs/2611.01859).
- Eurostat — Dataset `nrg_pc_205` (electricidad consumidores no domésticos UE/España): https://ec.europa.eu/eurostat

### Ángulo 3 — Privacidad, RGPD, AI Act y seguridad
- RGPD — Reglamento (UE) 2016/679: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679
- EU-US DPF — Decisión (UE) 2023/1795: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023D1795
- Tribunal General UE — *Latombe c. Comisión* (Asunto T-553/23): https://curia.europa.eu/juris/liste.jsf?num=T-553/23 *(apelación pendiente: C-703/25 P)*
- EDPB — Dictamen 28/2024: https://www.edpb.europa.eu/our-work-tools/documents/opinions-board/2024/opinion-282024-certain-data-protection-aspects_en
- Senado francés — Comparecencia Microsoft Francia sobre US CLOUD Act (10 jun 2025): https://www.senat.fr/compte-rendu-commissions/20250602/ce_commande.html#toc3
- CNIL / AEPD: https://www.cnil.fr/en/ai-how-to-sheets | https://www.aepd.es/es/areas-de-actuacion/innovacion-y-tecnologia/tratamientos-que-incluyen-inteligencia-artificial-ia
- AI Act — Reglamento (UE) 2024/1689: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- Digital Omnibus on AI — Reglamento (UE) 2026/1744 (CELEX `32026R1744`): https://eur-lex.europa.eu
- Comisión Europea / AI Office — Directrices GPAI y Código de Buenas Prácticas: https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models | https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Open Source Initiative — OSAID: https://opensource.org/osaid
- Privacidad e indemnización cloud: Anthropic (https://www.anthropic.com/legal/commercial-terms | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention), OpenAI (https://openai.com/enterprise-privacy/ | https://developers.openai.com/api/docs/guides/data-residency | https://openai.com/policies/business-terms/), Azure Foundry (https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy), AWS Bedrock (https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html | https://aws.amazon.com/service-terms/), Google Vertex AI (https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance | https://cloud.google.com/terms/generative-ai-indemnified-services).
- Seguridad LLM y cadena de suministro: [OWASP LLM Top 10](https://genai.owasp.org/llm-top-10/), [safetensors](https://github.com/huggingface/safetensors), CVEs verificados `CVE-2026-4372` y `CVE-2026-3059`.

### Ángulo 4 — Contexto largo, cuantización y uso de herramientas
- Contexto largo: Chroma *Context Rot* (https://trychroma.com/research/context-rot), RULER ([arXiv:2404.06654](https://arxiv.org/abs/2404.06654)), NoLiMa ([arXiv:2502.05167](https://arxiv.org/abs/2502.05167)), LongBench v2 ([arXiv:2412.15204](https://arxiv.org/abs/2412.15204)), RepoBench ([arXiv:2306.03091](https://arxiv.org/abs/2306.03091)), OpenAI [MRCR](https://huggingface.co/datasets/openai/mrcr) y [GraphWalks](https://huggingface.co/datasets/openai/graphwalks).
- Inferencia y KV-cache: PagedAttention ([arXiv:2309.06180](https://arxiv.org/abs/2309.06180)), RadixAttention ([arXiv:2312.07104](https://arxiv.org/abs/2312.07104)), DeepSeek-V2 MLA ([arXiv:2405.04434](https://arxiv.org/abs/2405.04434)), DeepSeek-V3.2 ([arXiv:2512.02556](https://arxiv.org/abs/2512.02556)), Qwen3 ([arXiv:2505.09388](https://arxiv.org/abs/2505.09388)), YaRN ([arXiv:2309.00071](https://arxiv.org/abs/2309.00071)), KIVI ([arXiv:2402.02750](https://arxiv.org/abs/2402.02750)), KVQuant ([arXiv:2401.18079](https://arxiv.org/abs/2401.18079)).
- Cuantización y *overthinking*: [arXiv:2412.21187](https://arxiv.org/abs/2412.21187), [arXiv:2501.03035](https://arxiv.org/abs/2501.03035), [arXiv:2504.04823](https://arxiv.org/abs/2504.04823), [arXiv:2504.02658](https://arxiv.org/abs/2504.02658), [arXiv:2509.23202](https://arxiv.org/abs/2509.23202), [arXiv:2512.02010](https://arxiv.org/abs/2512.02010), [arXiv:2606.00206](https://arxiv.org/abs/2606.00206), [arXiv:2606.15682](https://arxiv.org/abs/2606.15682).
- Herramientas, MCP, agentes y *constrained decoding*: [BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html), $\tau$-bench ([arXiv:2406.12045](https://arxiv.org/abs/2406.12045)), $\tau^2$-Bench ([arXiv:2506.07982](https://arxiv.org/abs/2506.07982)), MCP-Universe ([arXiv:2508.14704](https://arxiv.org/abs/2508.14704)), LiveMCPBench ([arXiv:2508.01780](https://arxiv.org/abs/2508.01780)), MCPMark ([arXiv:2509.24002](https://arxiv.org/abs/2509.24002)), SWE-bench Pro ([arXiv:2509.16941](https://arxiv.org/abs/2509.16941) / [V2 arXiv:2610.24206](https://arxiv.org/abs/2610.24206)), AgentLens ([arXiv:2611.12130](https://arxiv.org/abs/2611.12130)), *When Tools Fail, Agents Fabricate* ([arXiv:2611.15421](https://arxiv.org/abs/2611.15421)), *Let Me Speak Freely?* ([arXiv:2408.02442](https://arxiv.org/abs/2408.02442)), XGrammar ([arXiv:2411.15100](https://arxiv.org/abs/2411.15100)), CRANE ([arXiv:2502.09061](https://arxiv.org/abs/2502.09061) / [arXiv:2605.14084](https://arxiv.org/abs/2605.14084)).
