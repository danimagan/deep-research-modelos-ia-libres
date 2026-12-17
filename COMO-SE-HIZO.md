# 🔬 Cómo se hizo esta investigación

Este documento explica con total transparencia **cómo se planteó, ejecutó y verificó** el informe comparativo sobre modelos de razonamiento locales (*open-weight*) frente a modelos propietarios en la nube en 2026 ([`INFORME-FINAL.md`](INFORME-FINAL.md)).

---

## 💬 Prompt inicial de la investigación

El encargo exacto que dio origen a todo el proyecto fue el siguiente:

> «Usa la skill deep-research para elaborar un informe comparativo exhaustivo sobre el estado actual de los modelos de razonamiento locales (open-weight) en 2026 frente a los modelos propietarios en la nube para equipos de ingeniería de software. Analiza cuatro ángulos independientes: (1) benchmarks de programación y razonamiento verificados en fuentes primarias, (2) coste total de propiedad (TCO) en hardware local vs. APIs comerciales para un equipo de 15 desarrolladores, (3) privacidad, cumplimiento normativo europeo (RGPD / AI Act) y despliegue on-premise, y (4) limitaciones técnicas actuales en contexto largo y uso de herramientas. Incluye citas verificadas y señala claramente qué datos no tienen consenso o siguen sin resolver. Guarda este proyecto y su resultado final en ./modelos-ia»

> ℹ️ **Nota**
>
> **Transparencia sobre la skill `deep-research`:** durante la ejecución, una regla de protección del entorno bloqueó la lectura directa del archivo `SKILL.md` de la skill `deep-research`. Respetando íntegramente esa restricción, el trabajo se llevó a cabo aplicando la metodología equivalente de investigación profunda multiagente: cuatro subagentes `research` ejecutando búsquedas paralelas independientes, síntesis transversal por un agente coordinador y fases separadas de verificación cruzada, auditoría numérica y revisión de enlaces y privacidad.

---

## 🕸️ Arquitectura multiagente y flujo de trabajo

En lugar de realizar una única búsqueda secuencial, el estudio dividió el problema en **cuatro investigaciones paralelas e independientes** para evitar sesgos de confirmación entre ejes (por ejemplo, que las limitaciones técnicas condicionasen la estimación de costes antes de recoger los datos primarios) y consolidó todo en una fase posterior de contraste y síntesis.

```mermaid
flowchart TD
    A["Prompt inicial de investigación"] --> B["Agente coordinador: descomposición en 4 ángulos"]
    B --> C1["Subagente 1: Benchmarks y razonamiento"]
    B --> C2["Subagente 2: TCO local vs. APIs (15 devs)"]
    B --> C3["Subagente 3: Privacidad, RGPD y AI Act"]
    B --> C4["Subagente 4: Contexto largo, cuantización y herramientas"]
    C1 --> D["4 dossieres independientes en investigacion/"]
    C2 --> D
    C3 --> D
    C4 --> D
    D --> E["Verificación cruzada independiente de hitos 2026"]
    D --> F["Auditoría aritmética con Python (modelo_tco_15_devs.py)"]
    E --> G["Síntesis transversal y matriz de decisión (INFORME-FINAL.md)"]
    F --> G
    G --> H["Auditoría automatizada de enlaces canónicos y privacidad"]
    H --> I["Documentación y publicación en GitHub"]
```

### Roles participantes

| Rol | Responsabilidad concreta | Entregable principal |
| :--- | :--- | :--- |
| **Agente coordinador** | Descomposición del encargo, control de consistencia entre ángulos, contraste independiente de hitos críticos, redacción de la síntesis transversal y matriz de decisión. | [`INFORME-FINAL.md`](INFORME-FINAL.md) |
| **Subagente `research` 1** | Recopilación y contraste de leaderboards públicos/privados, *model cards*, auditorías de contaminación de benchmarks y estudios de productividad. | [`investigacion/01-benchmarks-programacion-razonamiento.md`](investigacion/01-benchmarks-programacion-razonamiento.md) |
| **Subagente `research` 2** | Dimensionamiento físico de VRAM y KV-cache para 15 desarrolladores, catálogo de hardware 2026, costes operativos España/UE, tarifas API/asiento y alternativas cloud europeas. | [`investigacion/02-tco-hardware-local-vs-apis-15-devs.md`](investigacion/02-tco-hardware-local-vs-apis-15-devs.md) |
| **Subagente `research` 3** | Análisis normativo europeo (RGPD, EU-US DPF, US CLOUD Act, AI Act y reforma 2026/1744), políticas ZDR de proveedores y riesgos de seguridad *open-weight*. | [`investigacion/03-privacidad-rgpd-ai-act-onpremise.md`](investigacion/03-privacidad-rgpd-ai-act-onpremise.md) |
| **Subagente `research` 4** | Revisión de literatura empírica (arXiv, congresos y benchmarks de herramientas/MCP) sobre contexto efectivo, cuantización y fallos agénticos multi-turno. | [`investigacion/04-contexto-largo-cuantizacion-herramientas.md`](investigacion/04-contexto-largo-cuantizacion-herramientas.md) |

---

## ✅ Fases de verificación y control de calidad

### 1. Priorización de fuentes primarias

Cada subagente priorizó fuentes primarias verificables frente a artículos secundarios o resúmenes de prensa:

- **Técnicas y científicas:** *leaderboards* oficiales, *model cards* en Hugging Face, artículos revisados y *preprints* en arXiv, y repositorios oficiales de herramientas como [vLLM](https://github.com/vllm-project/vllm), [SGLang](https://github.com/sgl-project/sglang), [LiteLLM](https://github.com/BerriAI/litellm), [safetensors](https://github.com/huggingface/safetensors) y [XGrammar](https://github.com/mlc-ai/xgrammar).
- **Económicas:** páginas oficiales de precios de APIs y proveedores cloud europeos, y la serie estadística **Eurostat `nrg_pc_205`** de electricidad no doméstica.
- **Jurídicas y regulatorias:** textos legales en EUR-Lex, jurisprudencia en InfoCuria, actas parlamentarias del Senado francés y guías oficiales del EDPB, la CNIL, la AEPD y la Comisión Europea.

### 2. Verificación cruzada independiente de hitos críticos de 2026

Antes de redactar el informe final, el agente coordinador volvió a comprobar de forma independiente los datos de mayor impacto estratégico de 2026:

- Vigencia y fechas exactas del **Reglamento (UE) 2026/1744 («Digital Omnibus on AI»)**.
- Tarifas vigentes de APIs comerciales (Anthropic y OpenAI) y tipo de cambio oficial del BCE del 17 de diciembre de 2026 (`1 EUR = 1,0711 USD`).
- Precios de electricidad industrial en España y la UE-27 según **Eurostat `nrg_pc_205`**.
- Alcance y versiones afectadas por vulnerabilidades críticas de la cadena de inferencia *open-weight*: **`CVE-2026-4372`** en [transformers](https://github.com/huggingface/transformers) de Hugging Face y **`CVE-2026-3059`** en [SGLang](https://github.com/sgl-project/sglang).

### 3. Auditoría aritmética reproducible

Para evitar errores de cálculo o redondeo al trasladar cifras entre dossieres y tablas, todas las cuentas del Ángulo 2 se trasladaron a [`calculos/modelo_tco_15_devs.py`](calculos/modelo_tco_15_devs.py), un script autocontenido en [Python](https://github.com/python/cpython) 3 sin dependencias externas. Todas las cifras de TCO anual, coste por desarrollador/mes y puntos de equilibrio del informe proceden directamente de su ejecución.

### 4. Separación explícita entre evidencia y cuestiones sin consenso

Tanto los cuatro dossieres como el capítulo 6 de [`INFORME-FINAL.md`](INFORME-FINAL.md) distinguen expresamente los hechos verificados de las áreas donde en diciembre de 2026 sigue sin existir consenso empírico, metodológico o jurídico (validez de benchmarks tras la retirada de SWE-bench Verified, efecto real de la caída de precios frente al consumo agéntico, casación del DPF en `C-703/25 P`, alcance práctico de la exención *open-source* del AI Act y generalización del RL agéntico en modelos locales medianos).

### 5. Auditoría automatizada de enlaces y privacidad

Antes de la publicación en GitHub se realizaron dos comprobaciones finales sobre toda la documentación:

- **Enlaces canónicos:** sustitución de enlaces de redirección o trazado por URLs directas y canónicas.
- **Privacidad y saneamiento:** revisión de todos los archivos para garantizar que no haya datos personales, correos privados, credenciales ni rutas locales del equipo, manteniendo `dmgtools` como autoría pública.

---

## 🔗 Documentos relacionados

- [Portada del repositorio (`README.md`)](README.md)
- [Informe comparativo final (`INFORME-FINAL.md`)](INFORME-FINAL.md)
- [Trazabilidad de fuentes y estructura (`fuentes-y-metodologia.md`)](fuentes-y-metodologia.md)
- [Modelo reproducible de TCO (`calculos/modelo_tco_15_devs.py`)](calculos/modelo_tco_15_devs.py)
