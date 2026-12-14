# Narration script aligned to Dropi's exact 4-block 60s structure:
#   0-10s : Quién eres y qué problema tenías (s1)
#  10-30s : Tu solución funcionando (s2)
#  30-50s : Qué mejora en tus órdenes entregadas (s3 + s4)
#  50-60s : Por qué debería ganar (s5)
VOICE = "es-EC-LuisNeural"
RATE = "+20%"

SCENES = [
    {"id": "s1", "lead": 0.12, "tail": 0.20, "cues": [
        ("Soy Víctor Banchón, dropshipper en Ecuador arrancando en Dropi sin órdenes.",
         "Soy Víctor Banchón, dropshipper en Ecuador arrancando en Dropi sin órdenes."),
        ("El problema: pautar a todo el país con una sola bodega quema dinero en zonas sin cobertura y devoluciones.",
         "El problema: pautar a todo el país con una sola bodega quema dinero en zonas sin cobertura y devoluciones."),
    ]},
    {"id": "s2", "lead": 0.12, "tail": 0.20, "cues": [
        ("Pre-Vuelo Logístico COD audita el MCP de Dropi antes de pautar: juego BASTA, $25.",
         "Pre Vuelo Logístico audita el MCP de Dropi antes de pautar: juego BASTA, veinticinco dólares."),
        ("12 ciudades × 4 transportadoras, sin órdenes previas ni datos personales.",
         "Doce ciudades por cuatro transportadoras, sin órdenes previas ni datos personales."),
        ("Nueva Loja: solo 2 de 4. Tena y Puerto Quito: hasta $8.33 en COD.",
         "Nueva Loja: solo dos de cuatro. Tena y Puerto Quito: hasta ocho treinta y tres."),
        ("En Prepago, el flete baja hasta $1.73 por orden.",
         "En prepago, el flete baja hasta un dólar setenta y tres."),
    ]},
    {"id": "s3", "lead": 0.12, "tail": 0.20, "cues": [
        ("¿Cómo mejora las entregas? Bodega Dual real: Guayaquil y Quito, 596 unidades.",
         "¿Cómo mejora entregas? Bodega Dual real: Guayaquil y Quito, quinientas noventa y seis unidades."),
        ("Costa sale de Guayaquil, Sierra de Quito: −$2.86 por orden y entrega más rápida.",
         "Costa sale de Guayaquil, Sierra de Quito: dos ochenta y seis menos por orden y entrega más rápida."),
    ]},
    {"id": "s4", "lead": 0.12, "tail": 0.20, "cues": [
        ("Subimos de 68% a 81% de entregas: +13 puntos con el mismo presupuesto.",
         "Subimos de sesenta y ocho a ochenta y uno por ciento de entregas: trece puntos más con el mismo presupuesto."),
        ("Fletes y stock: 100% reales del MCP. Tasas: modeladas con benchmarks.",
         "Fletes y stock, reales del MCP. Tasas, modeladas con benchmarks."),
    ]},
    {"id": "s5", "lead": 0.12, "tail": 0.30, "cues": [
        ("¿Por qué debe ganar? Previene devoluciones antes de pautar y funciona hoy con 0 órdenes.",
         "¿Por qué debe ganar? Previene devoluciones antes de pautar y funciona hoy con cero órdenes."),
        ("Replicable en los 11 países de Dropi. Pre-Vuelo Logístico COD.",
         "Replicable en los once países de Dropi. Pre Vuelo Logístico, cé, o, dé."),
    ]},
]
GAP = 0.08  # silence between cues inside a scene
