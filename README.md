# 📊 Modelos de Razonamiento Locales (*Open-Weight*) vs. Nube Propietaria (2026)

[![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg)](LICENSE)
![Fecha de corte](https://img.shields.io/badge/Corte-Diciembre%202026-brightgreen.svg)
[![Python 3](https://img.shields.io/badge/Python-3%20(sin%20dependencias)-3776AB.svg?logo=python&logoColor=white)](calculos/modelo_tco_15_devs.py)
[![Repositorio GitHub](https://img.shields.io/badge/GitHub-danimagan%2Fdeep--research--modelos--ia--libres-181717.svg?logo=github)](https://github.com/danimagan/deep-research-modelos-ia-libres)

Investigación comparativa exhaustiva sobre el estado real de los **modelos de razonamiento locales (*open-weight*) frente a los modelos propietarios en la nube** para un equipo europeo de **15 desarrolladores de software** (fecha de corte: **17 de diciembre de 2026**).

Este repositorio reúne tanto **qué se ha descubierto** (informe consolidado, cuatro dossieres independientes y modelo de costes reproducible) como **cómo se ha hecho** (prompt original, arquitectura multiagente y proceso de verificación).

---

## 🗺️ Navegación rápida

| Documento / Archivo | Qué contiene |
| :--- | :--- |
| **[`INFORME-FINAL.md`](INFORME-FINAL.md)** | **Empieza aquí.** Informe comparativo consolidado, síntesis transversal, matriz de decisión para 15 desarrolladores en la UE, mapa de cuestiones sin consenso y referencias primarias verificadas. |
| **[`COMO-SE-HIZO.md`](COMO-SE-HIZO.md)** | Transparencia metodológica completa: prompt exacto, arquitectura multiagente en paralelo, diagrama de flujo y controles de verificación. |
| **[`fuentes-y-metodologia.md`](fuentes-y-metodologia.md)** | Estructura del proyecto, trazabilidad de fuentes primarias y resumen de verificaciones cruzadas. |
| **[`calculos/modelo_tco_15_devs.py`](calculos/modelo_tco_15_devs.py)** | Script reproducible en [Python](https://github.com/python/cpython) (sin dependencias externas) que audita todos los escenarios de coste TCO y puntos de equilibrio. |
| **[`investigacion/01-benchmarks-programacion-razonamiento.md`](investigacion/01-benchmarks-programacion-razonamiento.md)** | Dossier 1: benchmarks públicos y privados, taxonomía de modelos 2026 y crisis metodológica de SWE-bench. |
| **[`investigacion/02-tco-hardware-local-vs-apis-15-devs.md`](investigacion/02-tco-hardware-local-vs-apis-15-devs.md)** | Dossier 2: dimensionamiento de VRAM/KV-cache, catálogo de hardware, costes ocultos en España/UE, tarifas API y alternativas intermedias. |
| **[`investigacion/03-privacidad-rgpd-ai-act-onpremise.md`](investigacion/03-privacidad-rgpd-ai-act-onpremise.md)** | Dossier 3: RGPD, estado del EU-US DPF y US CLOUD Act, AI Act tras el *Digital Omnibus on AI* (2026/1744) y seguridad de cadena de suministro *open-weight*. |
| **[`investigacion/04-contexto-largo-cuantizacion-herramientas.md`](investigacion/04-contexto-largo-cuantizacion-herramientas.md)** | Dossier 4: degradación de contexto efectivo (*Context Rot*), cuantización en modelos de razonamiento, uso de herramientas y ecosistemas MCP. |

---

## 🎯 Hallazgos clave de la investigación

| Área investigada | Conclusión principal (diciembre 2026) | Dossier |
| :--- | :--- | :---: |
| **1. Benchmarks y capacidad agéntica** | En pruebas públicas saturadas hay aparente paridad, pero en evaluaciones privadas anti-contaminación (*FrontierCode 2.0*, *AA Intelligence Index v5*) los modelos propietarios aventajan en **23–30 pp** en código agéntico. Además, los *open-weight* de frontera son MoE de **550B–2,8T parámetros** que no caben en hardware local de pyme. | [Ver dossier 1](investigacion/01-benchmarks-programacion-razonamiento.md) |
| **2. Coste Total de Propiedad (TCO)** | Para 15 desarrolladores, el *on-premise* profesional (**€83.727/año** en 4× RTX PRO 6000; **€246.099/año** en 8× H200, sin HA N+1) es **2,3×–10× más caro** que APIs comerciales con *prompt caching* (**€5.193–€36.929/año**) o planes por asiento (**€6.554–€33.610/año**) en uso moderado o intensivo. | [Ver dossier 2](investigacion/02-tco-hardware-local-vs-apis-15-devs.md) |
| **3. Privacidad, RGPD y AI Act** | La residencia UE en hiperescaladores de EE. UU. no elimina la exposición al **US CLOUD Act**, mientras el DPF sigue pendiente de casación (`C-703/25 P`). A cambio, autoalojar *open-weight* elimina la **indemnización de copyright** y traslada riesgos críticos de inferencia (`CVE-2026-4372`, `CVE-2026-3059`). | [Ver dossier 3](investigacion/03-privacidad-rgpd-ai-act-onpremise.md) |
| **4. Contexto largo y herramientas** | La ventana anunciada (128K–1M+) sufre *Context Rot* severo en código multiarchivo. Con 15 usuarios concurrentes, la KV-cache y los *thinking tokens* saturan la VRAM local; el PTQ agresivo induce sobre-razonamiento (4×–5× CoT) y los agentes locales medianos sufren fragilidad en ediciones `diff` y selección MCP. | [Ver dossier 4](investigacion/04-contexto-largo-cuantizacion-herramientas.md) |

> 💡 **Consejo**
>
> **Veredicto estratégico para 15 desarrolladores en la UE:** salvo requisito regulatorio o contractual de aislamiento físico (*air-gap*) o soberanía absoluta frente al US CLOUD Act, la opción óptima en 2026 **no es 100 % local, sino híbrida**: modelos propietarios de frontera vía VPC europea con ZDR y DPA para ingeniería compleja, combinados con modelos *open-weight* (en GPU dedicada europea en horario laboral o API *serverless*) para cargas sensibles al precio o altamente confidenciales.

---

## 🧮 Reproducir el modelo de costes (TCO)

Todos los cálculos económicos del informe están codificados en un script reproducible en [Python](https://github.com/python/cpython) 3 que utiliza únicamente la biblioteca estándar (sin paquetes externos) y el tipo de cambio oficial del BCE del 17 de diciembre de 2026 (`1 EUR = 1,0711 USD`).

### Requisitos

- [Git](https://github.com/git/git) (para clonar el repositorio)
- [Python](https://github.com/python/cpython) 3.10 o superior

### Ejecución

```bash
git clone https://github.com/danimagan/deep-research-modelos-ia-libres.git
cd deep-research-modelos-ia-libres
python3 calculos/modelo_tco_15_devs.py
```

El script imprime de forma auditable:

1. Coste anual y por desarrollador/mes de APIs comerciales y *serverless open-weight* en tres escenarios de uso (**Moderado**, **Intensivo** y **Agéntico pesado**).
2. Coste anual de planes comerciales por asiento para 15 desarrolladores.
3. Alternativas intermedias de GPU dedicada en la UE y pago por horario laboral (220 h/mes).
4. TCO anual de 5 configuraciones *on-premise* (amortización a 3 y 4 años, con stack 100 % abierto o con licencias opcionales).
5. Puntos de equilibrio en número de desarrolladores agénticos.

> ℹ️ **Nota**
>
> **Vigencia («foto fija») y cómo actualizar este estudio:** este informe refleja el estado del ecosistema a fecha de corte **17 de diciembre de 2026** (modelos, tarifas, benchmarks y normativa). Como el sector evoluciona con rapidez, puedes actualizar fácilmente el análisis en el futuro ajustando en [`calculos/modelo_tco_15_devs.py`](calculos/modelo_tco_15_devs.py) el tipo de cambio (`FX_USD_TO_EUR`), el tamaño del equipo (`NUM_DEVS`), las tarifas API (`TARIFFS`) o los costes *on-premise* (`ONPREM_CONFIGS`), y revisando los cuatro dossieres de [`investigacion/`](investigacion/) para incorporar nuevos modelos, precios de hardware o cambios regulatorios.

---

## 🔍 Cómo se ha hecho esta investigación

El proyecto se elaboró mediante una arquitectura **multiagente** (cuatro subagentes de investigación independientes en paralelo, un agente coordinador de síntesis transversal, verificación cruzada de hitos críticos de 2026 y auditoría aritmética en [Python](https://github.com/python/cpython)).

Consulta el proceso completo, el prompt exacto y el diagrama de flujo en **[`COMO-SE-HIZO.md`](COMO-SE-HIZO.md)**.

---

## 📄 Autoría y licencia

- **Autor:** `dmgtools`
- **Licencia:** [MIT](LICENSE)
