# Dossier de Investigación — Ángulo 2: TCO de Hardware Local (On-Premise) frente a APIs Comerciales y Nube para un Equipo de 15 Desarrolladores de Software (Diciembre 2026)

*Fecha de corte de la investigación: 17 de diciembre de 2026. Tipo de cambio de referencia BCE: **1 EUR = 1,0711 USD** (1 USD ≈ **0,9336 EUR**). Cifras sin IVA deducible (criterio estándar B2B).*

---

## 1. Requisitos de VRAM, ancho de banda y concurrencia para 15 desarrolladores

En programación asistida y agéntica con contextos largos (**32K–64K tokens por sesión activa**), la memoria **KV Cache** puede superar el tamaño de los pesos del modelo si los 15 desarrolladores operan concurrentemente. Con [vLLM](https://github.com/vllm-project/vllm) (*PagedAttention*) o [SGLang](https://github.com/sgl-project/sglang) (*RadixAttention*) y cuantización **FP8 del KV cache** se reduce aproximadamente a la mitad el consumo de caché frente a FP16, además de reutilizar prefijos comunes de repositorios.

| Clase de modelo open-weight | Pesos en VRAM | KV Cache 15 usuarios (32K) | KV Cache 15 usuarios (64K) | VRAM mínima recomendada (15 concurrentes) |
| :--- | :--- | :--- | :--- | :--- |
| **32B denso** (p. ej. Qwen 32B / DeepSeek-R1-Distill-32B, INT4) | ~18–20 GB | ~15–25 GB | ~35–50 GB | **1× 80–96 GB** (o 3×–4× 24–32 GB) |
| **70B denso** (p. ej. Qwen/Llama 70B, INT4 / INT8) | ~38–42 GB (INT4) / ~70 GB (INT8) | ~35–50 GB | ~70–100 GB (FP16 KV) / ~35–50 GB (FP8 KV) | **2× 80–96 GB** (160–192 GB) o **4× RTX 5090** (128 GB ajustado a 32K) |
| **235B MoE** (p. ej. Qwen3-235B-A22B, INT4 / FP8) | ~130–140 GB (INT4) / ~240–260 GB (FP8) | ~30–90 GB (según FP8/FP16 KV) | ~60–180 GB (según FP8/FP16 KV) | **4× 96 GB (384 GB)** para INT4/FP8 con FP8 KV, o **6×–8× 80 GB** |
| **671B MoE con MLA** (DeepSeek-R1 671B, INT4 / FP8) | ~350–400 GB (INT4) / ~650–700 GB (FP8) | ~15–25 GB (comprimido por MLA) | ~30–60 GB (MLA) | **8× RTX PRO 6000 (768 GB)** o **8× H200 / MI300X** (1,1–1,5 TB) |

---

## 2. Catálogo de hardware local (precios, especificaciones, TDP y concurrencia en 2026)

| Plataforma / Configuración | VRAM / Memoria total | Ancho de banda | TDP / Consumo pico | Precio de mercado verificado (2025–2026) | Idoneidad real para 15 desarrolladores concurrentes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NVIDIA DGX Spark** (GB10 Grace Blackwell) | 64 GB o 128 GB LPDDR5X unificada | **273 GB/s** | SFF escritorio (bajo consumo) | Base 64 GB: $3.999–$4.999; Founders 128 GB: **$6.950** (~€6.489) | **No apto como servidor central para 15 devs.** Kit monousuario; 273 GB/s limita modelos 70B densos a ~2,5–5 tok/s y satura colas con pocos usuarios. |
| **Apple Mac Studio M3 Ultra (512 GB)** *(descatalogado; sucesor M5 Ultra 512 GB >$22k / >€25k)* | 512 GB unificada | ~800 GB/s (M3 Ultra) hasta 1,2 TB/s en Ultra posteriores | **270 W** pico medido (9 W reposo; PSU 480 W) | Lanzamiento M3 Ultra 512 GB (mar 2025): **$9.499** / **€9.500–€10.005**; sucesor M5 Ultra 512 GB >**$22.000** / >**€25.000** | **Excelente monousuario, cuello de botella en equipo de 15.** En DeepSeek-R1 671B Q4 logra ~15–20 tok/s para 1 usuario, pero el rendimiento agregado se degrada a partir de ~5–8 flujos y el *prefill* >64K es muy inferior a GPUs servidor. |
| **Estación/Servidor 4× RTX 5090** (Blackwell consumo) | **128 GB** GDDR7 (4× 32 GB, sin ECC, PCIe 5.0 sin NVLink) | **1,792 GB/s** por GPU | **575 W/GPU** (sistema completo ~2,8–3,2 kW; PSU ≥3.000 W) | GPU MSRP $1.999; equipo completo 4× RTX 5090: **$13.000–$22.000+** (**€12.500–€20.000+**) | **Viable solo para modelos 32B–70B INT4.** Alto rendimiento/euro en FP4/FP8, pero limitado a 128 GB VRAM, sin soporte datacenter oficial ni ECC; exige refrigeración líquida o blower. |
| **Servidor 4× RTX PRO 6000 Blackwell** (Server/Workstation 96 GB) | **384 GB** GDDR7 ECC (4× 96 GB, PCIe 5.0 sin NVLink) | **1,792 GB/s** por GPU | **600 W/GPU** (300 W Max-Q); sistema 4× ~3,0 kW | Tarjeta canal real: **$15.000–$18.750** (**€15.500–€19.900** en UE; MSRP base inicial $8.565); servidor 4×: **$70.000–$95.000** (~€65,4k–€88,7k) | **«Punto dulce» técnico para 15 devs en modelos 70B FP8 y MoE 235B INT4/FP8.** FP4/FP8 nativo, MIG (hasta 4× 24 GB) y alta concurrencia (32–64 peticiones en vLLM/SGLang para MoE medianos). |
| **Servidor 8× RTX PRO 6000 Blackwell** (Server 4U) | **768 GB** GDDR7 ECC (PCIe 5.0 sin NVLink) | 1,792 GB/s por GPU | **6–7 kW** sistema completo | **$110.000–$190.000+** (~€102,7k–€177,4k) | **Apto para MoE 671B (DeepSeek-R1 FP8/FP4) y 480B** en un solo nodo para 15 devs; penalización en latencia multi-GPU por ausencia de NVLink frente a SXM. |
| **Servidor HGX 8× H100 SXM** | **640 GB** HBM3 (8× 80 GB + NVLink 4 900 GB/s) | **3,35 TB/s** por GPU | 700 W/GPU (~10 kW nodo) | **$280.000–$360.000** (media OEM $310k–$330k ≈ €289k–€308k) | Sobrado de cómputo para 15 devs, pero 640 GB queda justo para DeepSeek-R1 671B en FP8 (~650–700 GB). |
| **Servidor HGX 8× H200 SXM** | **1.128 GB** HBM3e (8× 141 GB + NVLink 4) | **4,8 TB/s** por GPU | 700 W/GPU (**~10–11 kW** nodo) | **$320.000–$420.000** (media Tier-1 **$370.000** ≈ €345,4k) | **Rendimiento sobrado** (DeepSeek-R1 671B FP8 con holgura total; 270–820 tok/s en SGLang/vLLM), pero **financieramente sobredimensionado** para 15 devs. |
| **Servidor HGX 8× B200 SXM** | **1.440–1.536 GB** HBM3e (8× 180/192 GB + NVLink 5 1,8 TB/s) | **Hasta 8,0 TB/s** por GPU | 1.000 W/GPU (**10–14+ kW** nodo; habitual DLC líquido) | **$360.000–$550.000** (media OEM $450k–$500k ≈ €420k–€467k) | Masivamente sobredimensionado (>300 tok/s por usuario en FP4/FP8 y decenas de miles de tok/s agregados). |
| **Servidor 8× AMD Instinct MI300X / MI325X** | **1.536 GB** HBM3 (MI300X) / **2.048 GB** HBM3e (MI325X) | **5,3 TB/s** / **6,0 TB/s** | 750 W/GPU (~6,5 kW MI300X) / 1.000 W/GPU (>10 kW MI325X) | 8× MI300X OEM: **$120.000–$150.000+** (~€112k–€140k); 8× MI325X: **$150.000–$180.000+** (~€140k–€168k) | Mejor relación VRAM/euro para 671B FP8 (~74% del rendimiento base de H200 por GPU); mayor esfuerzo operativo por ecosistema ROCm frente a CUDA. |

---

## 3. Componentes ocultos del TCO On-Premise (España / UE, 2026)

1. **Amortización:** 3 años realistas para una pyme de 15 devs sin carga *batch* secundaria (4 años escenario optimista).
2. **Electricidad empresarial (Eurostat `nrg_pc_205`):** España (2026-S1) **~€0,13/kWh** no domésticos sin IVA deducible; media UE-27 **€0,1837/kWh** (2025-S2) / **~€0,18/kWh** (2026-S1); tarifa comercial efectiva en CPD Madrid **€0,15–€0,19/kWh** (~€170–€220/mes por kW 24/7 con PUE).
3. **Refrigeración (PUE) y Colocation en Madrid:** PUE CPD Tier III 1,25–1,35 (oficina pequeña 1,45–1,60). Rack 42U en Madrid: 1–3 kW €500–€1.200+/mes; 4–10 kW €1.200–€2.500+/mes; 10–50 kW IA €3.000–€5.000+/mes.
4. **Garantía hardware OEM y licenciamiento:** Soporte hardware OEM 10%–15% CapEx/año. NVIDIA AI Enterprise opcional (evitable con stack OSS): $4.500/GPU/año (~€4.201/GPU/año).
5. **Ingeniería MLOps / DevOps en España (coste empresa):** Bruto senior DevOps/MLOps €60k–€80k+ × ~1,31 SS empresa = **€78.600–€98.250+/año** por 1,0 FTE. Dedicación realista sin HA: **0,25–0,50 FTE** (€21.250–€47.500/año; 0,60 FTE para ROCm).

### Resumen TCO Anual On-Premise (amortización 3 años, España/Madrid, sin HA N+1)

| Arquitectura On-Premise | CapEx aprox. | Amort. (3 años) | Colocation / Luz+Clima | Soporte OEM (12%) | MLOps (FTE) | **TCO anual (OSS)** | **€/dev/mes (15 devs)** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **A. 4× RTX 5090 (128 GB, oficina)** | €15.000 ($16k) | €5.000 | €2.400 *(luz PUE 1,45)* | €1.500 *(10%)* | €21.250 *(0,25 FTE)* | **€30.150/año** | **€168/dev/mes** |
| **B1. 4× RTX PRO 6000 (384 GB, colo)** | €79.360 ($85k) | €26.453 | €18.000 *(4–5 kW)* | €9.523 | €29.750 *(0,35 FTE)* | **€83.726/año** *(€100,5k c/NVAIE)* | **€465/dev/mes** |
| **B2. 8× RTX PRO 6000 (768 GB, colo)** | €149.380 ($160k) | €49.793 | €28.800 *(7–8 kW)* | €17.926 | €42.500 *(0,50 FTE)* | **€139.019/año** *(€172,6k c/NVAIE)* | **€772/dev/mes** |
| **C1. 8× MI300X (1.536 GB, colo)** | €130.707 ($140k) | €43.569 | €28.800 *(7–8 kW)* | €15.685 | €57.000 *(0,60 FTE ROCm)* | **€145.054/año** | **€806/dev/mes** |
| **C2. 8× H200 HGX (1.128 GB, colo)** | €345.440 ($370k) | €115.147 | €42.000 *(10–12 kW)* | €41.453 | €47.500 *(0,50 FTE)* | **€246.100/año** *(€279,7k c/NVAIE)* | **€1.367/dev/mes** |

---

## 4. Tarifas comerciales de APIs y planes por asiento vigentes (Diciembre 2026)

### 4.1 APIs comerciales y serverless open-weight (USD por 1M de tokens)

| Proveedor y Modelo | Input estándar | Output *(incl. razonamiento)* | Cached Input (Read) | Notas / Modificadores | Fuente oficial |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Anthropic Claude Sonnet 5.5** | **$2,00** | **$10,00** | **$0,10** *(0,05×)* | Cache write: $2,50 (5m) / $4,00 (1h); Batch −50%; `inference_geo` ×1,1 | https://platform.claude.com/docs/pricing |
| **Anthropic Claude Opus 5.5** | **$4,00** | **$20,00** | **$0,20** *(0,05×)* | Cache write: $5,00 (5m) / $8,00 (1h); contexto 1M | https://platform.claude.com/docs/pricing |
| **Anthropic Claude Fable 5.2** | **$8,00** | **$40,00** | **$0,20** *(0,025×)* | Gama superior frontier; contexto 1M | https://platform.claude.com/docs/pricing |
| **OpenAI o3** | **$2,00** | **$8,00** | **$0,50** *(−75%)* | Batch −50%; tokens de razonamiento facturados como output | https://platform.openai.com/docs/pricing |
| **OpenAI o4-mini** | **$1,10** | **$4,40** | **$0,275** *(−75%)* | Batch −50% | https://platform.openai.com/docs/pricing |
| **OpenAI codex-mini-latest** | **$1,50** | **$6,00** | **~$0,375** *(−75%)* | Variante especializada en código | https://platform.openai.com/docs/pricing |
| **OpenAI GPT-6.2 Sol / GPT-6.3 Astra** | **$2,00** / **$8–$10** | **$10,00** / **$40–$50** | Desc. 75–90% | Contexto >272K duplica input; residencia regional +10% | https://openai.com/api/pricing |
| **Google Gemini 2.5 Pro / 3.1 Pro (≤200K)** | **$1,25** / **$2,00** | **$10,00** / **$12,00** | **~$0,20** *(−90%)* | Caché explícita ~$4,50/1M tok/hora; >200K sube tarifa | https://ai.google.dev/gemini-api/docs/pricing |
| **Google Gemini 4 Hydrogen / Neon / Carbon** | **$1,50 / $3 / $4** | **$7,50 / $15 / $20** | Desc. 90–95% | Batch −50% | https://ai.google.dev/gemini-api/docs/pricing |
| **Fireworks AI: Qwen3-Coder-480B-A35B** | **$0,45** | **$1,80** | Con descuento caché | Open-weight serverless; Qwen3-Coder-30B-A3B: $0,15/$0,60 | https://fireworks.ai/pricing |
| **Together AI: DeepSeek-R1 / Qwen3-235B** | **$3,00** / **$0,20–$0,65** | **$7,00** / **$0,60–$3,00** | Con descuento caché | DeepSeek-R1 en Fireworks: $0,55–$2,80 in / $2,19–$8,80 out | https://docs.together.ai/docs/pricing |

### 4.2 Planes comerciales por asiento (15 desarrolladores)

| Plan | Tarifa por usuario/mes | Coste anual 15 devs (USD / EUR) | Condiciones y límites clave |
| :--- | :--- | :--- | :--- |
| **GitHub Copilot Business** | **$19** | $3.420 / **€3.193** | 1.900 créditos IA/usuario/mes |
| **GitHub Copilot Enterprise** | **$39** | $7.020 / **€6.554** | 3.900 créditos IA/usuario/mes; requiere GitHub Enterprise Cloud |
| **Cursor Teams (Premium / Super / Ultra)** | **$30 / $100 / $200** | $5,4k / $18k / $36k (**€5,0k / €16,8k / €33,6k**) | Cuotas semanales escaladas; exceso o modelos externos contra saldo |
| **Claude Team (Standard / Premium)** | **$25 / $100–$125** | $4,5k / $18k–$22,5k (**€4,2k / €16,8k–€21,0k**) | Incluye Claude Code en el cupo compartido; Premium ~5× capacidad |
| **Claude for Enterprise** | **$20** *(mín. 20 asientos)* + API | $4.800 base (**€4.481**) + consumo API | SCIM, auditoría y retención; 0 tokens incluidos en cuota base |

---

## 5. Consumo real de tokens y modelado en 3 escenarios (15 desarrolladores)

- **Telemetría publicada (Claude Code):** media profesional activa **$6–$13/día laborable** (~$150–$250/dev/mes sin optimizar), 90% por debajo de $30/día; *power-users* con agentes autónomos continuos >$500–$840/dev/mes.
- **Efecto caching y razonamiento:** en flujos agénticos, el 85%–95% del volumen de entrada son lecturas de caché (−90% a −95% de coste), por lo que la salida (código + tokens internos de razonamiento facturados a tarifa completa de output) representa el **65%–75%** de la factura final.

### Supuestos por desarrollador/mes (180 dev-meses/año)
- **Escenario 1 — Moderado:** 30M entrada (80% cache read, 10% cache write, 10% uncached) + 1,5M salida.
- **Escenario 2 — Intensivo:** 150M entrada (90% cache read, 4% cache write, 6% uncached) + 10M salida.
- **Escenario 3 — Agéntico pesado:** 450M entrada (92% cache read, 3% cache write, 5% uncached) + 30M salida (60%–75% razonamiento).

### Alternativas intermedias: GPU Cloud dedicada y VPC privada (2026)

1. **Hetzner Dedicated GPU (Alemania / Finlandia, RGPD estricto):** GEX45 (1× RTX PRO 4000 24 GB) €214/mes; GEX63 / GEX131 (1× RTX PRO 6000 Blackwell Max-Q 96 GB) €999–€1.499/mes (hardware y electricidad incluidos).
2. **OVHcloud (soberanía europea, sin CLOUD Act, pago por horas):** H100 PCIe 80 GB €2,80–€2,99/h (~€616–€658/mes en 220 h/mes de horario laboral); L40S 48 GB €1,55/h; A100 €1,85/h — https://www.ovhcloud.com/en/public-cloud/prices/.
3. **Neoclouds:** RunPod (RTX PRO 6000 $1,69–$2,79/h; H100 SXM $4,39–$4,79/h; H200 $5,29–$6,35/h; B200 $7,99–$10,57/h — https://www.runpod.io/pricing); Lambda Labs (H100 SXM $4,29–$4,59/h on-demand / $1,89–$2,10/h reserva; B200 $6,69–$6,99/h — https://lambda.com/pricing); Together AI (H100 $3,99/h on-demand; endpoint dedicado $5,49/h — https://docs.together.ai/docs/pricing); Fireworks AI (H100 dedicado $8,00/h — https://fireworks.ai/pricing).
4. **Hyperscalers VPC privada (Bedrock / Azure OpenAI / Vertex AI):** pago por token con +10% si se exige residencia regional estricta; *Provisioned Throughput* (PTUs / Model Units) mayoritariamente bajo presupuesto privado 24/7, antieconómico para 15 devs — https://aws.amazon.com/bedrock/pricing/, https://azure.microsoft.com/en-us/pricing/details/cognitive-services/openai-service/, https://cloud.google.com/vertex-ai/pricing.

---

## 6. Datos sin consenso o cuestiones abiertas

1. **Asimetría entre obsolescencia de hardware y «LLMflation» (~50× caída anual a calidad fija según Epoch AI, https://epoch.ai/data-insights/llm-inference-price-trends; https://arxiv.org/abs/2511.23351; https://arxiv.org/abs/2611.01859)** frente a la paradoja de Jevons en agentes autónomos.
2. **Tasa real de utilización (~24%–30% de horas semanales en oficina) y picos de concurrencia multi-agente (15–30 sesiones simultáneas).**
3. **Coste real de operación interna (0,05–0,10 FTE optimista vs. 0,25–0,60 FTE real en producción) y coste de alta disponibilidad N+1.**
4. **Volatilidad de tokens ocultos de razonamiento e invalidación de caché (multiplicador 2,5×–3× si falla el prefijo/TTL).**
5. **Brecha entre MSRP y precio real de calle (+80%–120% por escasez de GDDR7/HBM3e/DRAM).**
6. **Coste de oportunidad salarial:** en un equipo de €1,1M–€1,4M/año de masa salarial, una caída del 3%–5% de productividad por usar un modelo local menor equivale a **€35.000–€70.000/año**, superando la factura completa de APIs en escenarios moderado e intensivo.
