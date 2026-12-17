# Dossier de Investigación — Ángulo 3: Privacidad, Cumplimiento Normativo Europeo (RGPD y AI Act) y Despliegue On-Premise para Equipos de Ingeniería de Software (2026)

*Fecha de corte de la investigación: diciembre de 2026. Dossier base generado por el subagente de cumplimiento normativo y seguridad UE; pendiente de verificación cruzada final en la fase de síntesis.*

---

## 1. RGPD (Reglamento (UE) 2016/679): APIs en la Nube frente a Inferencia Local

**Texto normativo oficial:** Reglamento (UE) 2016/679 (CELEX `32016R0679`) — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679

### 1.1. Implicaciones de enviar código fuente, logs, esquemas, tickets y secretos a APIs en la nube vs. inferencia local

Tanto la autoridad francesa (**CNIL**, *AI How-to Sheets*: https://www.cnil.fr/en/ai-how-to-sheets y https://www.cnil.fr/en/ai-how-comply-regulations) como la española (**AEPD**, *Tratamientos que incluyen Inteligencia Artificial*: https://www.aepd.es/es/areas-de-actuacion/innovacion-y-tecnologia/tratamientos-que-incluyen-inteligencia-artificial-ia) desmontan la falsa premisa de que un repositorio de software «no contiene datos personales»:

- **PII oculta en entornos de ingeniería:** Los repositorios y contextos de asistentes de código (que leen archivos abiertos, terminal, árbol de directorios e historial) arrastran habitualmente datos personales: *fixtures* y volcados de pruebas con nombres/correos/teléfonos reales, *stack traces* y *logs* de depuración con direcciones IP, identificadores de usuario, *tokens* de sesión o *payloads* de producción, así como nombres de clientes, tickets de soporte y autores en comentarios o mensajes de *commit*.
- **Credenciales y secretos embebidos:** Claves de API, cadenas de conexión a bases de datos, llaves SSH privadas o lógica propietaria enviados a un punto final en la nube quedan expuestos a registros temporales de abuso, telemetría o incidentes en el proveedor, afectando a la seguridad del tratamiento (Art. 32 RGPD) y a la confidencialidad corporativa.
- **Diferencia estructural con la inferencia local / *on-premise*:** En la inferencia local (dentro del perímetro físico/lógico del responsable), el envío de contexto al LLM **no constituye una comunicación de datos a un tercero ni una transferencia internacional** (eliminando el riesgo del Capítulo V y del Art. 28 externo). Sin embargo, el tratamiento sigue sujeto a los principios internos del RGPD (base jurídica, minimización, limitación de finalidad, control de acceso y registro de actividades de tratamiento).

### 1.2. Roles, obligaciones clave y Dictamen 28/2024 del EDPB

- **Encargado del tratamiento (Art. 28 RGPD), DPA y subencargados:** Cuando un equipo de ingeniería consume una API comercial o *Enterprise* con contexto que pueda contener PII, la organización actúa como **responsable del tratamiento** y el proveedor cloud/IA debe actuar como **encargado del tratamiento** mediante un *Data Processing Addendum* (DPA) vinculante (Art. 28(3)), con control explícito sobre la lista de **subencargados** (Art. 28(2) y 28(4)) y prohibición contractual de reutilizar los datos para fines propios (como el entrenamiento de modelos fundacionales). Si el proveedor entrena modelos propios con los prompts (planes gratuitos/consumidor), actúa de facto como responsable independiente, quebrando la cadena de licitud del cliente.
- **Principio de minimización (Art. 5(1)(c)) y privacidad desde el diseño y por defecto (Art. 25):** Exigen medidas técnicas previas al envío del prompt (filtrado local de secretos y PII, limitación del alcance de archivos indexados por el IDE/agente, desactivación por defecto de telemetría y *logging* de contenido).
- **Evaluación de Impacto relativa a la Protección de Datos (EIPD/DPIA — Art. 35):** Obligatoria cuando el despliegue de asistentes de IA entrañe un alto riesgo por uso de nuevas tecnologías, acceso a repositorios con datos reales/entornos *staging* con PII, transferencias fuera del EEE o medición automatizada de la productividad de los desarrolladores (perfilado laboral). En sistemas de alto riesgo del AI Act, la EIPD del Art. 35 RGPD debe coordinarse con la Evaluación de Impacto en Derechos Fundamentales (FRIA, Art. 27 AI Act).
- **Dictamen 28/2024 del EDPB** (adoptado el 17/18 de diciembre de 2024 a petición de la DPC irlandesa bajo el Art. 64(2) RGPD — https://www.edpb.europa.eu/our-work-tools/documents/opinions-board/2024/opinion-282024-certain-data-protection-aspects_en):
  1. **Anonimato de modelos de IA:** El EDPB rechaza que un modelo entrenado con datos personales sea anónimo por defecto. Debe evaluarse caso por caso bajo un umbral muy estricto: la probabilidad de extraer datos personales (directamente o mediante prompts) debe ser **insignificante para todos y cada uno de los interesados** (*principio del eslabón más débil*).
  2. **Interés legítimo (Art. 6(1)(f)):** Puede invocarse en desarrollo y despliegue solo superando un test documentado en tres pasos (interés real y lícito, estricta necesidad frente a alternativas menos intrusivas como datos sintéticos y ponderación de derechos fundamentales; si el tratamiento es inesperado para los interesados —p. ej., *scraping*—, prevalecen sus derechos salvo salvaguardas robustas).
  3. **Efecto arrastre (*taint*) del desarrollo ilícito sobre el despliegue:** Un tratamiento ilícito en la fase de entrenamiento contamina el despliegue posterior si el modelo no es verdaderamente anónimo. Esto impone a los equipos que despliegan modelos de terceros (propietarios u *open-weight*) un deber de **diligencia debida sobre la cadena de suministro** (conectado con el Art. 28 y la responsabilidad proactiva de los Arts. 5(2) y 24) para verificar la procedencia y licitud del entrenamiento.

### 1.3. Transferencias internacionales (Capítulo V RGPD), estado del EU-US DPF en 2026 y US CLOUD Act

- **Estado del EU-US Data Privacy Framework (DPF) en 2026:**
  - Base normativa: Decisión de Ejecución (UE) 2023/1795 de la Comisión (julio de 2023, CELEX `32023D1795` — https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023D1795), apoyada en la *Executive Order 14086* y la creación del *Data Protection Review Court* (DPRC).
  - **Sentencia *Latombe c. Comisión* (Asunto T-553/23, 3 de septiembre de 2025):** El Tribunal General de la UE **desestimó el recurso de anulación** interpuesto por el diputado francés Philippe Latombe y **mantuvo vigente el DPF** (InfoCuria: https://curia.europa.eu/juris/liste.jsf?num=T-553/23). El Tribunal consideró que el DPRC ofrece garantías suficientes de independencia bajo el Art. 47 de la Carta y que *Schrems II* no exige necesariamente autorización judicial *ex ante* para la recogida masiva si existe control judicial *ex post* sólido, limitando además su examen al marco fáctico-jurídico de 2023.
  - **Recurso pendiente ante el TJUE y riesgo «Schrems III»:** Latombe recurrió en casación ante el Tribunal de Justicia de la UE (**Asunto C-703/25 P**). A diciembre de 2026, **el DPF sigue siendo legalmente válido**, pero la apelación está pendiente y organizaciones como *noyb* mantienen la amenaza de una impugnación vía cuestión prejudicial («Schrems III»), subrayando que la EO 14086 es una orden ejecutiva modificable por la presidencia estadounidense.
- **Conflicto US CLOUD Act (2018) vs. Art. 48 RGPD y residencia de datos en la UE:**
  - El *CLOUD Act* estadounidense obliga a las empresas bajo jurisdicción de EE. UU. a entregar datos bajo su «posesión, custodia o control» con independencia de su ubicación física (incluidos centros de datos en Fráncfort, Dublín o Madrid), en tensión directa con el **Art. 48 RGPD** (que prohíbe transferencias exigidas por autoridades de terceros países fuera de un tratado de asistencia judicial mutua / MLAT).
  - **Hito probatorio (10 de junio de 2025):** Ante la comisión de investigación del Senado francés sobre contratación pública y soberanía digital, Anton Carniaux (Director de Asuntos Públicos y Jurídicos de Microsoft Francia) declaró bajo juramento que **no podía garantizar** que los datos de ciudadanos franceses alojados en Europa no fueran entregados a autoridades estadounidenses ante una orden legal vinculante bajo el CLOUD Act (*«Non, je ne peux pas le garantir»*) — acta oficial del Senado francés: https://www.senat.fr/compte-rendu-commissions/20250602/ce_commande.html#toc3.
  - **Conclusión regulatoria (CNIL/SecNumCloud y AEPD):** **La residencia de datos es un parámetro técnico, pero la jurisdicción es una realidad jurídica.** Para sectores críticos, Administración Pública o secretos industriales sujetos a soberanía estricta (como exige *SecNumCloud* en Francia), el alojamiento en la UE con matrices estadounidenses no elimina la exposición extraterritorial.

### 1.4. Garantías reales de ZDR, no entrenamiento y residencia UE en proveedores cloud (2026)

| Proveedor | No entrenamiento (API / Enterprise) | Retención por defecto (*abuse monitoring*) | Zero Data Retention (ZDR) y elegibilidad | Residencia de datos UE | Excepciones y matices críticos verificados |
|---|---|---|---|---|---|
| **Anthropic** (API / Claude Enterprise) | Sí, por defecto bajo Commercial Terms (no aplica a planes Consumer Free/Pro/Max) | **30 días** para monitorización de abuso y depuración; contenido marcado por seguridad puede retenerse hasta **2 años** (puntuaciones de clasificación hasta 7 años) | Disponible solo bajo **acuerdo ZDR aprobado** (clientes elegibles API / Claude Code Enterprise); no almacena prompts/respuestas en reposo tras responder | **No nativa en API directa:** `inference_geo` solo admite `"us"` o `"global"` (datos en reposo en EE. UU.). Para residencia UE exige desplegar Claude vía **AWS Bedrock** o **Google Vertex AI** | ZDR no es absoluto: se conservan resultados de clasificadores *User Safety* y metadatos mínimos; algunos modelos frontera («Covered Models») o funciones nuevas pueden quedar excluidos temporalmente o requerir *Enterprise Frontier Safeguards* (EFS). |
| **OpenAI** (API / ChatGPT Enterprise) | Sí, por defecto en API, ChatGPT Enterprise y Edu | **Hasta 30 días** en registros de monitorización de abuso | Disponible previa **solicitud y aprobación comercial (Enterprise/API)**; excluye prompts/respuestas del almacenamiento persistente y de los logs de 30 días | **Sí (elegibles):** API vía proyecto nuevo configurado en Europa (`eu.api.openai.com`, no migrable retroactivamente) y ChatGPT Enterprise/Edu (EEE y Suiza) | Introdujo *Private Safety Processing* (PSP) para detección automatizada multisesión sin revisión humana manteniendo ZDR. En residencia UE, los datos de cuenta, métricas de sistema y facturación pueden seguir procesándose globalmente. |
| **Microsoft Azure OpenAI** (*Microsoft Foundry*) | Sí; los datos permanecen aislados en Azure y no se comparten con OpenAI ni entrenan modelos | **Hasta 30 días** para monitorización de abuso (revisores humanos autorizados ubicados en el EEE para despliegues EEE) | Mediante exención **Modified Abuse Monitoring** (acceso limitado previa solicitud empresarial); desactiva almacenamiento de prompts y revisión humana (`ContentLogging: false`) | **Sí:** despliegues regionales y **EU Data Zone** (Standard/Provisioned) confinan inferencia, almacenamiento y revisión humana al EEE | Incluso con *Modified Abuse Monitoring*, los clasificadores automatizados en tiempo real (filtros de contenido) siguen evaluando el tráfico al vuelo. Sujeto a jurisdicción matriz estadounidense (CLOUD Act). |
| **AWS Bedrock** | Sí por defecto; modelo *zero-operator access*, sin compartir prompts con proveedores terceros de modelos | **Sin retención de prompts/salidas por defecto** (salvo modelos terceros que exijan revisión) | Control granular por cuenta/proyecto y región vía modo `none` (aplicable centralizadamente mediante **SCPs**); bloquea con error los modelos que exijan retención | **Sí:** regiones UE dedicadas (Fráncfort, Irlanda, París, Estocolmo, etc.) y perfiles **Cross-Region Inference (CRIS) geográficos UE** (CloudTrail registra `inferenceRegion`) | Los perfiles *Global* de CRIS rompen la residencia UE. Algunos modelos terceros en Bedrock requieren modos `default`/`aws_review` si el fabricante exige control de abuso. |
| **Google Cloud Vertex AI** | Sí por defecto; prompts y respuestas no entrenan modelos fundacionales | Clasificadores automatizados; solicitudes marcadas por abuso pueden registrarse **hasta 90 días** para revisión humana | Posible combinando: (1) desactivar **caché implícita** (*implicit caching*), y (2) exención contractual/proyecto de *abuse logging* (Enterprise Master Agreement) | **Sí:** almacenamiento en reposo e inferencia confinados a región/multirregión `eu` | Usar el endpoint genérico `"global"` invalida la residencia UE. Ciertos modelos sujetos a *Advanced AI Safety Addendum* o modelos socios en Model Garden pueden imponer registro obligatorio incompatible con ZDR absoluto. |

**URLs oficiales verificadas de proveedores:**
- Anthropic Commercial Terms: https://www.anthropic.com/legal/commercial-terms
- Anthropic API & ZDR Docs: https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- OpenAI Enterprise Privacy: https://openai.com/enterprise-privacy/ y https://openai.com/security-and-privacy/
- OpenAI Data Residency in Europe: https://openai.com/index/introducing-data-residency-in-europe/ y https://developers.openai.com/api/docs/guides/data-residency
- OpenAI Business Terms: https://openai.com/policies/business-terms/
- Microsoft Azure OpenAI / Foundry Data Privacy: https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy
- AWS Bedrock Data Protection: https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html
- Google Cloud Vertex AI Data Governance: https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance

---

## 2. Reglamento de IA de la UE (AI Act — Reglamento (UE) 2024/1689) y Reforma «Digital Omnibus on AI» (2026)

**Textos normativos y guías oficiales:**
- Reglamento (UE) 2024/1689 (AI Act, CELEX `32024R1689`): https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- **Reglamento (UE) 2026/1744 («Digital Omnibus on AI»)**, adoptado el 8 de julio de 2026, publicado en el DOUE el 24 de julio de 2026 y en vigor el 27 de julio de 2026 (CELEX `32026R1744`, consultable en https://eur-lex.europa.eu).
- Directrices de la Comisión / AI Office sobre el alcance de las obligaciones para proveedores de modelos GPAI: https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models (y Q&A oficial: https://digital-strategy.ec.europa.eu/en/library/questions-and-answers-commissions-guidelines-scope-obligations-providers-general-purpose-ai).
- Código de Buenas Prácticas GPAI (*General-Purpose AI Code of Practice*): https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai y https://digital-strategy.ec.europa.eu/en/policies/drawing-gpai-code-practice.

### 2.1. Calendario real de entrada en vigor (actualizado tras el Digital Omnibus on AI 2026/1744)

| Fecha | Estado y obligaciones aplicables (post-Omnibus 2026/1744) |
|---|---|
| **2 de febrero de 2025** | Aplicables las **prácticas prohibidas (Art. 5)** y la **alfabetización en IA (Art. 4)**. *Nota 2026:* el Reglamento (UE) 2026/1744 reformuló el Art. 4(1) el 27/07/2026 pasando de obligación de resultado a obligación de medios razonables («tomar medidas para apoyar el desarrollo de la alfabetización», aclarando expresamente que no obliga a garantizar un nivel concreto por individuo). |
| **2 de agosto de 2025** | Aplicables las obligaciones de **modelos GPAI (Capítulo V)**, estructura de gobernanza y marcos sancionadores nacionales. Entrada operativa del **Código de Buenas Prácticas GPAI** (voluntario, ofrece presunción refutable de conformidad en Transparencia, Copyright y Seguridad/Riesgo sistémico). **Firmantes plenos:** OpenAI, Anthropic, Google, Microsoft, Mistral AI, Amazon, IBM y Cohere; **firma parcial:** xAI (solo Seguridad); **no firmó:** Meta. |
| **2 de agosto de 2026** | **No fue aplazada.** Aplicables las **obligaciones de transparencia del Art. 50** (chatbots, etiquetado de *deepfakes* y marcado de contenido sintético) y activación plena de los poderes de ejecución y sanción sobre modelos GPAI y prácticas prohibidas. |
| **2 de diciembre de 2026** | Fin del periodo transitorio para el marcado legible por máquina en modelos generativos *legacy* comercializados antes del 02/08/2026 + aplicación de dos nuevas prohibiciones añadidas al Art. 5 (*deepfakes* íntimos no consentidos y CSAM). |
| **2 de diciembre de 2027** | **Aplazada desde el 2 de agosto de 2026:** sistemas de IA de **alto riesgo autónomos del Anexo III** (selección de personal/RRHH, evaluación crediticia, biometría, infraestructuras críticas, etc.). |
| **2 de agosto de 2028** | **Aplazada desde el 2 de agosto de 2027:** sistemas de IA de **alto riesgo integrados como componentes de seguridad en productos regulados del Anexo I** (maquinaria, productos sanitarios, juguetes, etc.). |

### 2.2. Posición jurídica del equipo de ingeniería: *Deployer* frente a *Provider* (Art. 25 y Art. 3(23))

Un equipo de ingeniería de software que utiliza un LLM (propietario u *open-weight*) para asistencia al desarrollo, revisión de código, documentación o RAG interno sobre repositorios propios actúa, por regla general, como **responsable del despliegue (*deployer*)** y **no** desarrolla un sistema de alto riesgo. Sus deberes principales inmediatos son el cumplimiento del Art. 4 (alfabetización en IA del equipo) y, si hay interacción o contenido sintético externo, el Art. 50 (transparencia).

No obstante, conforme al **Art. 25(1)** (*Responsabilidades a lo largo de la cadena de valor de la IA*) y el **Art. 3(23)** (*Modificación sustancial*), el equipo **pasa a ser legalmente proveedor (*provider*)** —asumiendo las obligaciones completas del Art. 16 y evaluación de conformidad del Art. 43— si concurre cualquiera de tres supuestos:
1. **Marca propia (Art. 25(1)(a)):** Poner su nombre o marca comercial en un sistema de IA de alto riesgo ya comercializado.
2. **Modificación sustancial (Art. 25(1)(b)):** Introducir una modificación sustancial en un sistema de alto riesgo que siga siendo de alto riesgo.
3. **Cambio de finalidad prevista (Art. 25(1)(c)):** Modificar el uso previsto de un sistema que no era de alto riesgo (incluyendo un sistema basado en un GPAI o un modelo *open-weight*) de modo que pase a encajar en un caso de uso de **alto riesgo del Anexo III**, **incluso sin tocar una sola línea de código ni los pesos del modelo**.

**¿Cuándo el *fine-tuning* o el RAG convierten al equipo en proveedor de un modelo GPAI?**
- **RAG y *prompt engineering*:** No modifican los pesos del modelo base; a nivel de modelo GPAI no convierten al equipo en proveedor de GPAI (aunque el sistema resultante sí puede pasar a ser un *sistema* de alto riesgo bajo el Art. 25(1)(c) según su finalidad).
- ***Fine-tuning* a nivel de modelo GPAI:** Según las Directrices oficiales de la Comisión/AI Office sobre modelos GPAI, los ajustes menores o adaptaciones estándar (como PEFT/LoRA sobre un modelo fundacional grande) **no** convierten al modificador en proveedor de un nuevo modelo GPAI. Como umbral indicativo cuantitativo, la Comisión señala que las obligaciones de proveedor GPAI se transfieren cuando **el cómputo de modificación supera un tercio (1/3) del cómputo original de entrenamiento** del modelo base o cuando se alteran sustancialmente las capacidades/perfil de seguridad. En tal caso, las obligaciones se acotan generalmente a las modificaciones introducidas.
- **Deber de cooperación (Art. 25(2)):** Si el equipo se convierte en proveedor bajo el Art. 25(1), el proveedor inicial debe cooperar facilitando acceso técnico e información necesaria, **salvo** que dicho proveedor haya prohibido expresamente en sus términos o documentación la conversión del sistema en uno de alto riesgo.

### 2.3. Exenciones para modelos *open-source* / *open-weight* (Art. 2(12), Art. 53(2), Considerandos 102–104)

Las Directrices de la Comisión fijan dos umbrales técnicos clave de cómputo acumulado:
- **$10^{23}$ FLOPs (indicativo):** Umbral de entrenamiento a partir del cual un modelo con capacidades generales se clasifica indicativamente como **modelo GPAI** sujeto al Art. 53.
- **$10^{25}$ FLOPs (Art. 51(2)):** Umbral de presunción de **modelo GPAI con riesgo sistémico** sujeto a las obligaciones reforzadas del Art. 55.

Bajo el **Art. 53(2)** y el **Art. 2(12)**, la exención para modelos *open-source* es **parcial y estrictamente condicionada**:
- **Qué SÍ queda exento:** Documentación técnica para la AI Office y autoridades (Art. 53(1)(a), Anexo XI), paquete para integradores *downstream* (Art. 53(1)(b), Anexo XII) y representante autorizado en la UE.
- **Qué NO queda exento NUNCA:** Política de cumplimiento de derechos de autor de la UE respetando reservas TDM del Art. 4(3) de la Directiva DSM (Art. 53(1)(c)) y publicación del **resumen suficientemente detallado** del contenido de entrenamiento (Art. 53(1)(d)).
- **Condiciones acumulativas cuya ruptura anula por completo la exención:** ausencia de riesgo sistémico, parámetros/arquitectura públicos, licencia libre y de código abierto sin monetización (Considerando 103). Licencias restrictivas como **Llama Community License** (límite 700M MAU, AUP) o variantes comerciales de Qwen no cumplen la **Open Source AI Definition (OSAID)** (https://opensource.org/osaid) y corren el riesgo legal de perder la exención del Art. 53(2), frente a licencias permisivas estándar como MIT o Apache 2.0.

### 2.4. Propiedad intelectual, riesgo copyleft e indemnización de copyright

- **Contagio copyleft vs. infracción por regurgitación:** Las licencias *open-weight* habituales no imponen copyleft viral sobre las salidas, pero sí existe riesgo de **regurgitación de fragmentos protegidos o GPL/AGPL** procedentes de corpus opacos.
- **Brecha de indemnización (*indemnification gap*):** Google Cloud Vertex AI, Microsoft Azure OpenAI (CCC), OpenAI (*Copyright Shield*), Anthropic (Commercial Terms) y AWS Bedrock (Sección 50.10 solo para modelos Amazon Nova/Titan) ofrecen indemnización de IP en planes comerciales. **Ningún fabricante de modelos *open-weight* autoalojados ofrece indemnización de copyright.**

---

## 3. Arquitectura de Despliegue On-Premise / Soberano y Seguridad Open-Weight (2026)

### 3.1. Stack de referencia para inferencia y control soberano en 2026

1. **Capa de inferencia:** [vLLM](https://github.com/vllm-project/vllm) (*PagedAttention*), [SGLang](https://github.com/sgl-project/sglang) (*RadixAttention* / *prefix caching* agresivo para agentes), [llama.cpp](https://github.com/ggml-org/llama.cpp) (GGUF / CPU+GPU).
2. **Plano de control / AI Gateway:** [LiteLLM](https://github.com/BerriAI/litellm) Proxy Enterprise (enrutado multi-backend, claves virtuales, cuotas RPM/TPM), Bifrost.
3. **Identidad, autenticación y autorización:** SSO/OIDC/JWT con [Keycloak](https://github.com/keycloak/keycloak) o [Authentik](https://github.com/goauthentik/authentik) y RBAC por equipo.
4. **DLP, escaneo de secretos, *guardrails* y auditoría:** [NVIDIA NeMo Guardrails](https://github.com/NVIDIA/NeMo-Guardrails), Llama Guard, escaneo local de PII/secretos, SIEM vía OpenTelemetry/Prometheus sin registro en texto plano del contenido del prompt.
5. **Entornos *air-gapped*:** Red sin salida a internet, *NetworkPolicies* estrictas, registro de contenedores [Harbor](https://github.com/goharbor/harbor) escaneado con [Trivy](https://github.com/aquasecurity/trivy), almacén interno de artefactos con *commit pinning* y verificación de hashes.

### 3.2. Riesgos de seguridad específicos de modelos *open-weight* (evidencia 2025–2026)

1. **Cadena de suministro de pesos (`pickle` vs. `safetensors` y `trust_remote_code`):** Uso obligatorio de [safetensors](https://github.com/huggingface/safetensors) y `weights_only=True`. Vulnerabilidades críticas en 2026: `CVE-2026-4372` (RCE en Hugging Face `transformers` < v5.3.0 eludiendo `trust_remote_code=False` mediante `_attn_implementation_internal`) y `CVE-2026-5241`.
2. **Servidores de inferencia (patrón «ShadowMQ», 2025–2026):** Sockets ZeroMQ sin autenticación deserializando con `pickle.loads()` (patrón `CVE-2024-50050`), con CVEs críticos en 2026 en SGLang (`CVE-2026-3059` CVSS 9.8, `CVE-2026-3060`, `CVE-2026-15969`, `CVE-2026-15976`, `CVE-2026-86793`), vectores en vLLM (parcheados en `v0.32.0`), riesgos de seguridad de memoria en `llama.cpp` y SSRF/deserialización en proxies.
3. **Prompt injection en agentes y *abliteration*:** Según [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/), LLM01 (*Prompt Injection*) y LLM03 (*Excessive Agency*) obligan a aislar agentes locales en contenedores efímeros sin salida a red (*Zero-Trust Agent Harnesses*) y controles deterministas externos.

---

## 4. Datos sin Consenso o Cuestiones Abiertas en 2026

1. **Estabilidad futura del EU-US DPF ante el TJUE («Schrems III»):** Apelación `C-703/25 P` pendiente tras la sentencia *Latombe* (`T-553/23`).
2. **Frontera jurídica entre «open-weight» y «open-source» bajo el Art. 53(2) AI Act:** Falta de jurisprudencia sobre licencias tipo Llama/Qwen y el alcance de «monetización» del Considerando 103.
3. **Interpretación operativa de «modificación sustancial» (Art. 25 y Art. 3(23)):** Cómo evaluar acumulativamente LoRAs, destilación y agentes RAG complejos frente al umbral orientativo de 1/3 del cómputo.
4. **Responsabilidad por código generado con licencias incompatibles y «contaminación» por entrenamiento ilícito (Dictamen 28/2024 EDPB).**
5. **Eficacia real de las «nubes soberanas» de hiperescaladores estadounidenses frente al US CLOUD Act y Art. 48 RGPD.**
6. **Implantación práctica del Digital Omnibus on AI (Reglamento (UE) 2026/1744)** y cumplimiento de plazos CEN/CENELEC antes de diciembre de 2027.

---

## 5. Índice Consolidado de Referencias Verificadas

- RGPD — Reglamento (UE) 2016/679: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32016R0679
- EU-US DPF — Decisión de Ejecución (UE) 2023/1795: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32023D1795
- Tribunal General UE — *Latombe c. Comisión*, Asunto T-553/23: https://curia.europa.eu/juris/liste.jsf?num=T-553/23
- EDPB — Dictamen 28/2024: https://www.edpb.europa.eu/our-work-tools/documents/opinions-board/2024/opinion-282024-certain-data-protection-aspects_en
- Senado francés — Comparecencia Microsoft Francia (10/06/2025): https://www.senat.fr/compte-rendu-commissions/20250602/ce_commande.html#toc3
- CNIL: https://www.cnil.fr/en/ai-how-to-sheets | https://www.cnil.fr/en/ai-how-comply-regulations
- AEPD: https://www.aepd.es/es/areas-de-actuacion/innovacion-y-tecnologia/tratamientos-que-incluyen-inteligencia-artificial-ia
- AI Act — Reglamento (UE) 2024/1689: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32024R1689
- Digital Omnibus on AI — Reglamento (UE) 2026/1744 (CELEX `32026R1744`): https://eur-lex.europa.eu
- Comisión Europea / AI Office — Directrices GPAI y Q&A: https://digital-strategy.ec.europa.eu/en/library/guidelines-scope-obligations-providers-general-purpose-ai-models | https://digital-strategy.ec.europa.eu/en/library/questions-and-answers-commissions-guidelines-scope-obligations-providers-general-purpose-ai
- Comisión Europea / AI Office — Código de Buenas Prácticas GPAI: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai | https://digital-strategy.ec.europa.eu/en/policies/drawing-gpai-code-practice
- Open Source Initiative — OSAID: https://opensource.org/os-ai-definition | https://opensource.org/osaid
- Anthropic: https://www.anthropic.com/legal/commercial-terms | https://platform.claude.com/docs/en/manage-claude/api-and-data-retention
- OpenAI: https://openai.com/enterprise-privacy/ | https://openai.com/index/introducing-data-residency-in-europe/ | https://developers.openai.com/api/docs/guides/data-residency | https://openai.com/policies/business-terms/ | https://openai.com/index/new-models-and-developer-products-announced-at-devday/
- Microsoft Azure OpenAI / Foundry: https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy
- AWS Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/data-protection.html | https://aws.amazon.com/service-terms/
- Google Cloud Vertex AI: https://cloud.google.com/vertex-ai/generative-ai/docs/data-governance | https://cloud.google.com/terms/service-specific | https://cloud.google.com/terms/generative-ai-indemnified-services
- OWASP LLM Top 10: https://genai.owasp.org/llm-top-10/
- Hugging Face Safetensors: https://huggingface.co/docs/safetensors | https://github.com/huggingface/safetensors
