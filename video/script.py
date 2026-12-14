# Narration script: each cue = (display subtitle, spoken text). One cue = one TTS clip.
VOICE = "es-EC-LuisNeural"
RATE = "+12%"

SCENES = [
    {"id": "s1", "lead": 0.2, "tail": 0.35, "cues": [
        ("Arrancas en Dropi Ecuador y pautas a todo el país con una sola bodega.",
         "Arrancas en Dropi Ecuador y pautas a todo el país con una sola bodega."),
        ("Y estás quemando presupuesto en zonas sin cobertura y en devoluciones contra entrega.",
         "Y estás quemando presupuesto en zonas sin cobertura y en devoluciones contra entrega."),
    ]},
    {"id": "s2", "lead": 0.15, "tail": 0.3, "cues": [
        ("Pre-Vuelo Logístico COD consulta en vivo el MCP de Dropi: juego BASTA, $25.",
         "El Pre Vuelo Logístico consulta en vivo el MCP de Dropi: juego BASTA, veinticinco dólares."),
        ("12 ciudades × 4 transportadoras, sin órdenes ni datos personales.",
         "Doce ciudades por cuatro transportadoras, sin órdenes ni datos personales."),
        ("Nueva Loja: solo 2 de 4. Tena y Puerto Quito: COD hasta $8.33.",
         "Nueva Loja: solo dos de cuatro. Tena y Puerto Quito: hasta ocho treinta y tres contra entrega."),
        ("Con Prepago, el flete baja entre $0.86 y $1.73.",
         "Con prepago, el flete baja hasta un dólar setenta y tres."),
    ]},
    {"id": "s3", "lead": 0.15, "tail": 0.3, "cues": [
        ("Innovación: Bodega Dual. Guayaquil + Quito, 596 unidades combinadas.",
         "Innovación: Bodega Dual. Guayaquil y Quito, quinientas noventa y seis unidades."),
        ("Costa sale de Guayaquil, Sierra de Quito: −$2.86 por orden y entrega más rápida.",
         "Costa sale de Guayaquil, Sierra de Quito: dos ochenta y seis menos por orden, y entrega más rápida."),
    ]},
    {"id": "s4", "lead": 0.15, "tail": 0.3, "cues": [
        ("De 68% a 81% de órdenes entregadas: +13 puntos con el mismo presupuesto.",
         "De sesenta y ocho a ochenta y uno por ciento de órdenes entregadas: trece puntos más, con el mismo presupuesto."),
        ("Fletes y stock: 100% reales del MCP. Tasas: modeladas con benchmarks COD.",
         "Fletes y stock, reales del MCP. Las tasas de entrega, modeladas con benchmarks."),
    ]},
    {"id": "s5", "lead": 0.15, "tail": 0.45, "cues": [
        ("Pre-Vuelo Logístico COD: menos devoluciones desde el primer clic.",
         "El Pre Vuelo Logístico, cé, o, dé: menos devoluciones desde el primer clic."),
    ]},
]
GAP = 0.12  # silence between cues inside a scene
