# Paquete de Entrega Completo — Hackatón MCP Dropi (Ecuador)

Todos los textos debajo están calibrados contra la **Rúbrica Oficial (Numeral 10.2)**, las **Reglas de Privacidad y Transparencia (Numerales 8.3 y 14)** y los **límites exactos de caracteres (Numeral 8.2)**.

---

## 1. Identificación de la solución

### Título (máx. 80 caracteres)
```text
Llega: auditoría de entregabilidad COD antes de pautar con Dropi MCP
```

### Descripción (máx. 2.500 caracteres)
```text
Llega es un asistente de IA conectado al MCP oficial de Dropi + un Artifact interactivo que audita la entregabilidad real de un producto en Ecuador ANTES de gastar el primer dólar en pauta publicitaria. El flujo que ejecuta se llama Pre-Vuelo Logístico COD.

¿Qué falencia resuelve?
La mayoría de dropshippers (especialmente al arrancar o lanzar un producto nuevo) eligen un artículo mirando solo su margen teórico y lanzan pauta abierta nacional con un solo proveedor. Eso dispara devoluciones evitables por tres causas: (1) tráfico hacia zonas periféricas/amazónicas donde faltan transportadoras o el flete COD se encarece hasta +92% y el tránsito largo provoca rechazo en puerta; (2) elegir una transportadora subóptima por ruta; y (3) depender de un único proveedor expuesto a quiebres de stock o envíos interregionales lentos.

¿Cómo funciona en vivo con el MCP de Dropi Ecuador?
Sin necesidad de tener órdenes previas ni exponer datos de compradores, el flujo ejecuta en tiempo real:
1. Auditoría de catálogo y stock real (`list_products` con `get_stock=true`) para identificar el producto y proveedores respaldo del mismo artículo.
2. Matriz real de cobertura y fletes en 12 ciudades de Costa, Sierra, Amazonía y periferia (`list_carriers`, `list_departments`, `search_cities`, `quote_shipping`) comparando GINTRACOM, VELOCES, SERVIENTREGA y LAARCOURIER.
3. Detección automática de Bodega Dual: en nuestra auditoría real del juego de mesa BASTA, el MCP reveló stock en Guayaquil (ID 117844, 376 uds, $7.00) y en Quito (ID 91736, 100 uds, $5.75; respaldo ID 210844, 120 uds, $7.50). Despachar Sierra desde Quito ahorra $2.86 USD/orden ($1.25 costo + $1.61 flete) y convierte envíos nacionales en entregas locales rápidas, con 596 uds de stock combinado.
4. Comparativa real COD vs Prepago (`cash_on_delivery=false`): detectó que en Nueva Loja solo operan 2/4 transportadoras (Servientrega y Veloces no disponibles) y en Tena/Puerto Quito el flete COD llega a $8.33, mientras que pasar esas zonas a Prepago ahorra $0.86–$1.73 en flete y elimina el rechazo en puerta.

El Artifact entrega un semáforo geográfico para segmentar Ads (Zona Verde COD, Amarilla con transportadora fija, Roja solo Prepago/excluir) y un simulador con fórmula explícita que proyecta pasar de 68% a 81% de órdenes entregadas (+13 pp / +19.1% más entregas con el mismo presupuesto).
```

---

## 2. Cuestionario (5 preguntas · máx. 800 caracteres cada una)

### Pregunta 1 — Impacto potencial en órdenes efectivamente entregadas (35%)
```text
Cifra de partida: 68% de entrega (68 de 100 órdenes/mes) en pauta abierta nacional con 1 bodega, calculada así: [75% tráfico urbano × 75% entrega + 25% periferia × 58% entrega] − 5% cancelaciones por quiebre/demora = 65.8%–68.0%.
Cifra esperada: 81% (81 de 100 órdenes/mes), +13 puntos porcentuales (+19.1% más entregas con el mismo presupuesto de pauta).
Cálculo y supuestos: al usar datos reales del MCP para (1) excluir zonas rojas de baja cobertura en Ads COD (sube base a 78%), (2) activar Bodega Dual Guayaquil+Quito para entregas locales rápidas (+4 pp menos enfriamiento) y (3) tener 3 proveedores con 596 uds de stock (−1% quiebre residual), se obtiene 78% + 4% − 1% = 81%. Supuestos: benchmarks COD LATAM; fletes y costos son 100% reales del MCP.
```

### Pregunta 2 — Problema operativo real que resuelve (20%)
```text
Como dropshipper en Ecuador arrancando sin historial de órdenes, el mayor riesgo al lanzar pauta es quemar presupuesto en devoluciones antes de aprender qué rutas fallan. Hoy el panel de Dropi permite ver productos y cotizar envíos uno a uno, pero no cruza stock, proveedores respaldo, cobertura real por transportadora ni diferencias COD vs Prepago entre ciudades. Con nuestro Pre-Vuelo detectamos en minutos brechas reales invisibles a simple vista: en Nueva Loja Servientrega y Veloces no tienen cobertura, en Tena y Puerto Quito el flete COD llega a $8.33 (+92% vs Guayaquil $4.34) y el mismo producto BASTA tenía bodegas separadas en Guayaquil y Quito que permiten entregas más rápidas y $2.86 más baratas en Sierra.
```

### Pregunta 3 — Innovación y creatividad (20%)
```text
La mayoría de soluciones en e-commerce reaccionan tarde (cuando la devolución o novedad ya ocurrió). Llega innova aplicando su Pre-Vuelo Logístico COD como ingeniería logística preventiva ANTES del primer clic en pauta:
1. Convierte el MCP de Dropi en un radar de "Bodega Dual" que descubre automáticamente proveedores del mismo producto en Costa (Guayaquil) y Sierra (Quito) para reducir días de tránsito y evitar el rechazo en puerta.
2. Cruza en vivo cotizaciones `cash_on_delivery=true` vs `false` para definir matemáticamente en qué ciudades pautar COD, qué transportadora fijar y dónde ofrecer incentivo de Prepago.
3. Funciona desde el día cero (incluso con 0 órdenes), sin perfilar compradores ni crear bases paralelas.
```

### Pregunta 4 — Cómo usa la inteligencia artificial y el MCP (15%)
```text
Usa 5 herramientas reales de lectura del MCP oficial de Dropi Ecuador (`https://mcp.dropi.co/mcp`): `list_carriers`, `list_departments`, `list_products(get_stock=true)`, `search_cities` y `quote_shipping` (en modo COD y Prepago). La IA orquesta automáticamente la búsqueda de proveedores respaldo del mismo producto, resuelve 12 ciudades de Costa, Sierra y Amazonía, cotiza en vivo las 4 transportadoras (GINTRACOM, VELOCES, SERVIENTREGA, LAARCOURIER) y sintetiza las reglas de segmentación para Ads, asignación de bodega dual y ahorro en Prepago dentro de un Artifact interactivo. Cumple estrictamente las reglas: nunca llama `create_order` ni consulta ni almacena datos personales de compradores.
```

### Pregunta 5 — Qué funciona hoy de verdad y qué está simulado (10%)
```text
100% REAL HOY (ejecutado en vivo contra mi cuenta de Dropi Ecuador vía MCP): listado de 4 transportadoras y 24 provincias, búsqueda de productos con stock real (IDs 117844 con 376 uds en GYE, 91736 con 100 uds y 210844 con 120 uds en UIO), resolución de 12 ciudades, cotización real de fletes COD y detección de falta de cobertura en Nueva Loja/ciudades intermedias, y cotización real en modo Prepago (`cash_on_delivery=false`).
SIMULADO (declarado con transparencia): al tener 0 órdenes previas en mi cuenta, las tasas de entrega proyectadas (68% base vs 81% esperado) y el simulador de utilidad mensual en el Artifact usan benchmarks estándar de COD LATAM como supuestos explícitos, no historial propio.
```

---

## 3. Detalles de la Solución

* **Tipo de solución:** Artifact o página interactiva + Prompt / Flujo MCP
* **Herramienta de IA usada:** Claude / Orca ADE conectado al MCP oficial de Dropi (`https://mcp.dropi.co/mcp`)
* **Archivos adjuntos (2 de 3 permitidos):**
  1. `pre-vuelo-cod-ecuador.html` (Artifact interactivo autocontenido con datos reales del MCP de Dropi Ecuador)
  2. `prompt-pre-vuelo-cod.md` (Prompt maestro reutilizable para cualquier producto y país de Dropi)

### Ejemplo de solicitud y resultado esperado (máx. 2.000 caracteres)
```text
SOLICITUD DEL USUARIO:
"Ejecuta un Pre-Vuelo Logístico COD en Dropi Ecuador para el producto 'BASTA Juego de mesa' con precio de venta de $25.00 USD. Evalúa stock y proveedores respaldo, cotiza 12 ciudades (Costa, Sierra y Amazonía) en COD y Prepago, y dime cómo segmentar pauta para maximizar entregas."

RESULTADO ESPERADO (DATOS REALES DEL MCP DROPI ECUADOR):
1. Bodega Dual y Stock (list_products):
- Costa (Guayaquil): ID 117844, costo $7.00, stock 376 uds.
- Sierra (Quito): ID 91736, costo $5.75, stock 100 uds + Backup ID 210844, costo $7.50, stock 120 uds. Stock combinado: 596 uds.
- Hallazgo: despachar Sierra desde Quito reduce flete de $5.95 a $4.34 y costo en $1.25 (ahorro $2.86/orden + entrega local rápida).

2. Semáforo de 12 Ciudades (quote_shipping real a $25 USD):
- ZONA VERDE (4/4 carriers, pautar COD libre): Guayaquil ($4.34 GINTRACOM) y Quito ($4.34 GINTRACOM desde Bodega UIO).
- ZONA AMARILLA (3/4 carriers, VELOCES no disponible; fijar GINTRACOM $5.95): Cuenca, Manta, Ambato, Santo Domingo, Machala, Esmeraldas, Loja.
- ZONA ROJA (excluir COD o solo Prepago): Nueva Loja (solo 2/4 carriers; Servientrega y Veloces no disponibles), Tena y Puerto Quito (Servientrega COD $8.33).

3. Conversión COD → Prepago (cash_on_delivery=false):
- Puerto Quito Servientrega baja $8.33 → $6.61 (-$1.72); Nueva Loja GINTRACOM baja $5.95 → $5.09 (-$0.86); Guayaquil Servientrega baja $5.40 → $3.67 (-$1.73).

4. Impacto modelado (supuestos explícitos):
- Sin Pre-Vuelo: 68% entrega (68/100 órdenes).
- Con Pre-Vuelo: 81% entrega (81/100 órdenes; +13 pp / +19.1% entregas) y ahorro logístico directo en Sierra y devoluciones evitadas.
```

---

## 4. Guion del Video de 60 Segundos (en español · máx. 1080p · SIN música con copyright)

> **Tip de oro (Numeral 10.3):** La Etapa 1 usa **transcripción automática** del video. Habla claro, a ritmo natural, sin música de fondo, grabando tu pantalla en **1080p** (NO 4K) mientras navegas las 4 pestañas de `pre-vuelo-cod-ecuador.html`.

* **[0:00 – 0:10] Gancho + Problema (Pantalla: Pestaña 1 — Resumen Ejecutivo):**
  *"Hola, soy dropshipper en Ecuador arrancando en Dropi. El mayor error al lanzar pauta es vender a todo el país con un solo proveedor y quemar dinero en devoluciones por zonas sin cobertura o envíos lentos."*

* **[0:10 – 0:26] Demostración MCP Real — Matriz 12 Ciudades (Pantalla: Pestaña 2 — clic en filtros y botón "Ver Ahorro Prepago"):**
  *"Creé Pre-Vuelo Logístico COD conectado en vivo al MCP oficial de Dropi. Sin tener órdenes previas ni datos de compradores, audité el juego BASTA en doce ciudades de Ecuador: el MCP reveló que en Nueva Loja Servientrega y Veloces no tienen cobertura, que en Tena y Puerto Quito el flete contra entrega sube a ocho dólares con treinta y tres, y que pasar esas zonas a prepago ahorra hasta un dólar setenta y tres en flete."*

* **[0:26 – 0:42] Innovación — Bodega Dual (Pantalla: Pestaña 3 — Bodega Dual Costa + Sierra):**
  *"Además descubrió una Bodega Dual real: stock en Guayaquil y dos proveedores en Quito con quinientas noventa y seis unidades combinadas. Enrutar Costa desde Guayaquil y Sierra desde Quito ahorra dos dólares ochenta y seis por orden y entrega más rápido."*

* **[0:42 – 0:55] Impacto en Entregas — 35% Rúbrica (Pantalla: Pestaña 4 — mueve brevemente el slider de órdenes):**
  *"Con estas reglas antes de pautar —y aclarando que los fletes son cien por ciento reales del MCP y las tasas son modeladas con benchmarks— proyectamos subir de sesenta y ocho a ochenta y un por ciento de órdenes entregadas: trece puntos más con el mismo presupuesto."*

* **[0:55 – 1:00] Cierre:**
  *"Pre-Vuelo Logístico COD: menos devoluciones desde el primer clic."*

---

## 5. Checklist Anti-Descalificación antes de subir (Cierre: HOY 12:00 m.)

- [ ] Inscrito dentro de tu cuenta de **Dropi Ecuador** en la Sección Hackathon (2 casillas legales aceptadas).
- [ ] Video grabado en **MP4 o MOV**, **máx. 60 segundos** (ideal: 55–58s), **máx. 1080p (NO 4K)**, **< 200 MB**, **SIN música**.
- [ ] Cero datos personales de compradores y cero tokens/llaves visibles en pantalla.
- [ ] Adjuntar `pre-vuelo-cod-ecuador.html` y `prompt-pre-vuelo-cod.md`.
- [ ] Marcar las 4 declaraciones obligatorias y poner tu número de WhatsApp activo (te avisan hoy en la tarde si pasas a la final de las **7:00 p.m.**!).
