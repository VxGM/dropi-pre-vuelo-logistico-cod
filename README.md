# Llega

**Auditoría de entregabilidad y Bodega Dual para dropshippers de Dropi Ecuador, antes de gastar el primer dólar en pauta.**

**Llega** es el producto; el flujo que ejecuta se llama **Pre-Vuelo Logístico COD**. Solución para la **Hackatón MCP Dropi 2026** (Ecuador): se conecta al MCP oficial de Dropi (`https://mcp.dropi.co/mcp`) y entrega un Artifact interactivo que responde una sola pregunta: *¿este producto, desde estas bodegas, hacia estas ciudades, realmente se va a entregar?*

---

## El problema

Un dropshipper que arranca (o que lanza un producto nuevo) elige por margen teórico y pauta a todo el país con un solo proveedor. Las devoluciones evitables nacen de tres causas:

1. **Cobertura geográfica**: zonas periféricas y amazónicas donde faltan transportadoras o el flete contra entrega se encarece, y el tránsito largo provoca rechazo en puerta.
2. **Transportadora subóptima por ruta**: el mismo envío cuesta distinto según carrier y modalidad.
3. **Proveedor único**: quiebres de stock y despachos interregionales lentos.

Hoy el panel de Dropi permite ver productos y cotizar envíos uno a uno, pero no cruza stock, proveedores respaldo, cobertura real por transportadora y diferencias COD vs Prepago entre ciudades.

## Qué hace

| Paso | Herramienta del MCP | Resultado |
|---|---|---|
| Audita catálogo y stock real | `list_products(get_stock=true)` | Producto + proveedores respaldo del mismo artículo |
| Resuelve geografía | `list_departments`, `search_cities`, `list_carriers` | Matriz de 12 ciudades × 4 transportadoras |
| Cotiza en vivo | `quote_shipping` (COD y Prepago) | Flete real por ruta y ahorro al pasar a prepago |
| Sintetiza | IA + Artifact | Semáforo de pauta, plan de Bodega Dual y simulador de impacto |

Nunca se llama `create_order` ni se consultan ni almacenan datos personales de compradores.

## Hallazgos reales (auditoría del 14/12/2026)

Producto auditado: **BASTA — Juego de Mesa**, precio de venta `$25.00 USD`.

- **Bodega Dual Costa + Sierra.** Stock real en Guayaquil (`ID 117844`, `$7.00`, 376 uds) y dos proveedores en Quito (`ID 91736`, `$5.75`, 100 uds; respaldo `ID 210844`, `$7.50`, 120 uds). Total combinado: **596 uds**. Enrutar Sierra desde Quito ahorra **`$2.86 USD/orden`** (`$1.25` costo + `$1.61` flete) y convierte envíos nacionales en entregas locales.
- **Brechas de cobertura.** En Nueva Loja (Sucumbíos) SERVIENTREGA y VELOCES no están disponibles: solo **2 de 4** carriers.
- **Flete COD elevado.** En Tena y Puerto Quito, SERVIENTREGA COD llega a **`$8.33`** (`+92%` frente a Guayaquil `$4.34`).
- **Ahorro COD → Prepago** (`cash_on_delivery=false`): **`$0.86` a `$1.73`** por orden (Puerto Quito `$8.33 → $6.61`; Guayaquil `$5.40 → $3.67`) y elimina el rechazo en puerta.

## Real vs modelado (transparencia)

- **100% real del MCP**: catálogo, stock y costos por proveedor, provincias, ciudades, transportadoras disponibles y cotizaciones de flete en modo COD y Prepago.
- **Modelado con supuestos explícitos**: las tasas de entrega (`68%` base → `81%` esperado, `+13 pp`) y el simulador de utilidad usan benchmarks estándar de COD en LATAM, no historial propio (la cuenta no tiene órdenes).

## Contenido del repositorio

```
pre-vuelo-cod-ecuador.html   Artifact interactivo autocontenido (4 pestañas)
prompt-pre-vuelo-cod.md      Prompt maestro reutilizable para cualquier producto/país
ENTREGA-HACKATHON-DROPI.md   Paquete de entrega: textos, cuestionario y guion del video
video/                       Pipeline de render del video de 60 s (HTML → MP4)
```

El Artifact tiene cuatro pestañas: resumen ejecutivo con score de entregabilidad, matriz ordenable de 12 ciudades × 4 transportadoras con toggle COD/Prepago, comparativa de Bodega Dual y simulador de impacto con fórmula explícita.

## Cómo usarlo

**Artifact** — abre `pre-vuelo-cod-ecuador.html` en cualquier navegador. Es un archivo estático autocontenido: sin servidor, sin llamadas externas y sin credenciales.

**Pre-Vuelo con el MCP** — conecta el MCP de Dropi a tu asistente de IA, adjunta `prompt-pre-vuelo-cod.md` y pide la auditoría de un producto y país.

**Regenerar el video** — requiere Python 3.13, `ffmpeg` y `edge-tts`:

```bash
cd video
python tts.py          # narración por cues + timeline.json
python render.py       # frames 1920×1080 @30fps + video_silent.mp4
python mix.py          # mezcla narración y video final
```

## Cumplimiento de las bases

- Video en español, **1920×1080**, menos de 60 s, sin música con derechos de autor.
- Cero datos personales de compradores y cero llaves o tokens.
- Cero pedidos de prueba: solo se usaron herramientas de lectura del MCP.
- Declaración explícita de qué funciona en vivo y qué está modelado.

> Nota de propiedad intelectual (Numeral 13 de los T&C): la entrega de la Hackatón cede los derechos patrimoniales del caso de uso a Dropi.
