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
Llega audita la entregabilidad real de un producto en Dropi ANTES de gastar el primer dólar en pauta, usando el MCP oficial de Dropi.

Problema: hoy el dropshipper elige por margen teórico y pauta a todo el país con una sola bodega. Pierde en zonas sin cobertura, en el flete COD que se dispara y en envíos interregionales lentos que terminan en rechazo en la puerta.

PASO A PASO FUNCIONAL
1. Conecta el MCP https://mcp.dropi.co/mcp y abre el Artifact público. No se instala nada y no hace falta tener órdenes previas.
2. Catálogo y respaldo: list_products("BASTA", get_stock=true) devuelve el producto y tres proveedores del mismo artículo: Guayaquil 117844 (376 uds, $7.00) y Quito 91736 (100 uds, $5.75) con respaldo 210844 (120 uds, $7.50). Total: 596 uds.
3. Geografía: list_carriers, list_departments y search_cities resuelven 12 ciudades de Costa, Sierra, Amazonía y periferia.
4. Cotización: quote_shipping por ciudad y transportadora (GINTRACOM, VELOCES, SERVIENTREGA, LAARCOURIER) en contra entrega, y otra vez con cash_on_delivery=false para medir el ahorro en prepago.
5. Lectura del Artifact: pestaña 1, mapa con semáforo y tarifas por ciudad; pestaña 2, matriz ordenable de 12 ciudades por 4 transportadoras con selector COD/Prepago; pestaña 3, costo aterrizado de una bodega frente a bodega dual; pestaña 4, simulador con la fórmula de impacto.
6. Decisión: las zonas verdes se pautan en COD desde la bodega local, las amarillas fijan GINTRACOM y confirman dirección, las rojas se excluyen o pasan a prepago. Costa despacha desde Guayaquil y Sierra desde Quito.

Hallazgos reales: Nueva Loja opera con 2 de 4 transportadoras; en Tena y Puerto Quito el COD llega a $8.33, un 92% más que en Guayaquil; el prepago ahorra de $0.86 a $1.73 por orden; la bodega dual ahorra $2.86 por orden en Sierra.

Qué es real y qué está modelado: catálogo, stock, cobertura y fletes son 100% reales del MCP. Las tasas de entrega (68% a 81%) son un modelo con benchmarks COD declarados, porque la cuenta no tiene órdenes.

Reutilizable: el mismo prompt maestro sirve para cualquier producto y país de Dropi; solo cambia el producto y el precio de venta.

Reglas cumplidas: solo herramientas de lectura, sin datos personales de compradores y sin órdenes de prueba.
```

---

## 2. Cuestionario (5 preguntas · máx. 800 caracteres cada una)

### Pregunta 1 — Impacto potencial en órdenes efectivamente entregadas (35%)
```text
Cifra de partida: 68 de cada 100 órdenes al mes, con pauta nacional y una sola bodega. Cálculo: [75% del tráfico en ciudades principales × 75% de entrega + 25% en periferia × 58%] − 5% de cancelaciones = 65.8%–68%.

Cifra esperada: 81 de cada 100 (+13 puntos, +19.1% de entregas con el mismo presupuesto).

Cómo genera más entregas: el MCP muestra dónde no hay cobertura o el flete COD se dispara, y esas zonas salen de la pauta COD (sube a 78%); la bodega dual despacha cada región desde su ciudad, con menos tránsito y menos rechazo en la puerta (+4 pp); y los 596 uds de respaldo reducen el quiebre (−1 pp). 78 + 4 − 1 = 81%.

Supuestos: tasas base de benchmarks COD regionales; fletes, stock y cobertura salen reales del MCP de Dropi Ecuador.
```

### Pregunta 2 — Problema operativo real que resuelve (20%)
```text
Como dropshipper arrancando, mi operación es lanzar productos nuevos con pauta nacional y una sola bodega, y el patrón se repite en cada lanzamiento. En la auditoría de 12 ciudades, 3 quedan en zona roja (Nueva Loja, Tena, Puerto Quito) y 7 en amarilla porque VELOCES no cubre: eso es 1 de cada 4 órdenes donde la entrega falla.

El costo: en zona roja el COD llega a $8.33 contra $4.34 en Guayaquil (+92%). Si 25 de cada 100 órdenes caen ahí y se rechaza un 40%, son ~10 devoluciones; cada una cuesta ida y vuelta (1.4× el flete, ~$11.7) → ~$117, más ~$45 de CPA perdida ($4.50 × 10). Cerca de $160 por cada 100 órdenes y campaña.

Hoy lo descubro orden por orden, cuando ya pagué el flete. Llega lo detecta antes de pautar. Fletes reales del MCP; la tasa de rechazo es benchmark declarado.
```

### Pregunta 3 — Innovación y creatividad (20%)
```text
Las herramientas del ecosistema optimizan la venta: producto, pauta, costo. Llega optimiza si el pedido se entrega. Tres diferencias:

1. Descubre la bodega dual: el MCP revela el mismo producto en dos regiones (117844 en Guayaquil, 91736 en Quito) y Llega lo vuelve regla de despacho. Nadie enruta por región antes de vender.
2. Compara contra entrega y prepago por ciudad, y decide dónde fijar transportadora, dónde excluir y dónde pedir pago anticipado. El ahorro sale en dólares, no en opiniones.
3. Sirve el día cero: no necesita historial, así que un dropshipper nuevo audita antes de gastar el primer dólar.

Por eso se copia: cualquier usuario de Dropi lo corre en dos minutos con su cuenta y obtiene zonas rojas y ahorro por orden, sin integraciones.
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
SOLICITUD A LLEGA
"Audita el juego de mesa BASTA en Dropi Ecuador, precio de venta $25.00 USD. Revisa stock y proveedores de respaldo, cotiza 12 ciudades de Costa, Sierra y Amazonía en contra entrega y prepago, y dime cómo segmentar la pauta para maximizar órdenes entregadas."

RESULTADO ESPERADO (datos reales del MCP de Dropi Ecuador)

1. Producto y respaldo · list_products
- Guayaquil 117844: costo $7.00, 376 uds.
- Quito 91736: costo $5.75, 100 uds.
- Respaldo Quito 210844: costo $7.50, 120 uds.
- Stock combinado: 596 uds.
- Bodega dual: despachar Sierra desde Quito baja el flete de $5.95 a $4.34 y el costo en $1.25. Ahorro de $2.86 por orden, con entrega local.

2. Semáforo de 12 ciudades · quote_shipping
- Verde, pautar COD libre: Guayaquil ($4.34 GINTRACOM) y Quito ($4.34 desde la bodega local).
- Amarilla, COD con transportadora fija: Cuenca, Manta, Ambato, Santo Domingo, Machala, Esmeraldas y Loja. VELOCES no cubre; fijar GINTRACOM a $5.95.
- Roja, excluir COD o pasar a prepago: Nueva Loja (2 de 4 transportadoras), Tena y Puerto Quito (COD hasta $8.33).

3. Prepago · cash_on_delivery=false
- Puerto Quito, SERVIENTREGA: $8.33 a $6.61 (-$1.72).
- Guayaquil, SERVIENTREGA: $5.40 a $3.67 (-$1.73).
- Nueva Loja, GINTRACOM: $5.95 a $5.09 (-$0.86).

4. Impacto proyectado, supuestos declarados
- Sin auditoría: 68 de cada 100 órdenes entregadas.
- Con Llega: 81 de cada 100 (+13 pp, +19.1% de entregas con el mismo presupuesto).

ENTREGABLE
Artifact con el mapa de cobertura, la matriz de 12 por 4, la comparación de bodega dual y el simulador editable.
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
