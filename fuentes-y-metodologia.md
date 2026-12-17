# 🧭 Metodología, Estructura del Proyecto y Trazabilidad de Fuentes

Este directorio recoge el proyecto completo de investigación comparativa sobre **modelos de razonamiento locales (*open-weight*) frente a modelos propietarios en la nube para equipos de ingeniería de software en 2026**.

## 🗂️ Estructura de archivos

- [`README.md`](README.md): portada del repositorio, síntesis ejecutiva, mapa de navegación e instrucciones para reproducir el modelo TCO.
- [`COMO-SE-HIZO.md`](COMO-SE-HIZO.md): explicación detallada del proceso multiagente, prompt inicial exacto, diagrama de flujo y controles de calidad aplicados.
- [`INFORME-FINAL.md`](INFORME-FINAL.md): informe comparativo consolidado, con síntesis transversal, matriz de decisión para un equipo europeo de 15 desarrolladores, mapa de cuestiones sin consenso y referencias primarias verificadas.
- [`calculos/modelo_tco_15_devs.py`](calculos/modelo_tco_15_devs.py): script en [Python](https://github.com/python/cpython) reproducible y sin dependencias externas que verifica todos los cálculos del modelo TCO (APIs con *prompt caching*, planes por asiento, GPU cloud europea en horario laboral y 5 configuraciones *on-premise* a 3 y 4 años).
- `investigacion/`: dossieres detallados generados por cuatro subagentes de investigación independientes en paralelo:
  1. [`investigacion/01-benchmarks-programacion-razonamiento.md`](investigacion/01-benchmarks-programacion-razonamiento.md) — Benchmarks públicos y privados, taxonomía de modelos 2026 y crisis metodológica.
  2. [`investigacion/02-tco-hardware-local-vs-apis-15-devs.md`](investigacion/02-tco-hardware-local-vs-apis-15-devs.md) — Hardware local, costes ocultos España/UE, tarifas API/asiento y alternativas intermedias.
  3. [`investigacion/03-privacidad-rgpd-ai-act-onpremise.md`](investigacion/03-privacidad-rgpd-ai-act-onpremise.md) — RGPD, EU-US DPF, US CLOUD Act, AI Act + Digital Omnibus on AI (2026/1744) y seguridad *open-weight*.
  4. [`investigacion/04-contexto-largo-cuantizacion-herramientas.md`](investigacion/04-contexto-largo-cuantizacion-herramientas.md) — Contexto efectivo (*Context Rot*), KV-cache, cuantización y agentes con herramientas/MCP.

## 🔬 Metodología de investigación y verificación

1. **Descomposición en cuatro ángulos independientes:** Cuatro subagentes `research` ejecutaron búsquedas web paralelas sobre fuentes primarias (leaderboards oficiales, *model cards* de Hugging Face, artículos en arXiv, documentación oficial de precios y privacidad de proveedores, textos de EUR-Lex, sentencias en InfoCuria, actas parlamentarias y organismos europeos como EDPB, CNIL, AEPD y Eurostat).
2. **Verificación cruzada e independiente:** Durante la fase de síntesis se comprobaron de forma independiente hitos críticos de 2026 —entre ellos el **Reglamento (UE) 2026/1744 («Digital Omnibus on AI»)**, las tarifas oficiales vigentes de Anthropic y OpenAI, los datos de electricidad industrial **Eurostat `nrg_pc_205`** y las vulnerabilidades **`CVE-2026-4372`** (en [transformers](https://github.com/huggingface/transformers) de Hugging Face) y **`CVE-2026-3059`** ([SGLang](https://github.com/sgl-project/sglang))— y se normalizaron todos los enlaces para conservar únicamente URLs canónicas directas.
3. **Verificación aritmética reproducible:** Todas las tablas de costes y puntos de equilibrio del Ángulo 2 fueron auditadas ejecutando `python3 calculos/modelo_tco_15_devs.py` con el tipo de cambio de referencia del BCE del 17 de diciembre de 2026 (`1 EUR = 1,0711 USD`).
4. **Separación explícita de consenso vs. incertidumbre:** Cada ángulo y el capítulo 6 del informe final identifican expresamente las áreas donde no existe consenso empírico, metodológico o jurídico en diciembre de 2026.

> ℹ️ **Nota**
>
> **Transparencia sobre ejecución:** la lectura directa del archivo `SKILL.md` de la skill `deep-research` fue bloqueada por una regla de protección del entorno. El proyecto se ejecutó respetando íntegramente esa restricción mediante la arquitectura equivalente de investigación profunda multiagente con cuatro subagentes `research` en paralelo y fase posterior de verificación cruzada (ver detalle completo en [`COMO-SE-HIZO.md`](COMO-SE-HIZO.md)).
