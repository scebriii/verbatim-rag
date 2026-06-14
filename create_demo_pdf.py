from fpdf import FPDF
import os

os.makedirs("docs", exist_ok=True)

class PDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 8, "TechVision AI  |  Informe Estrategico 2025", align="R")
        self.ln(4)
        self.set_draw_color(220, 220, 220)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(4)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(160, 160, 160)
        self.cell(0, 6, f"Pagina {self.page_no()}  |  Confidencial", align="C")

    def h1(self, txt):
        self.set_font("Helvetica", "B", 13)
        self.set_text_color(30, 64, 175)
        self.ln(5)
        self.cell(0, 8, txt)
        self.ln(10)
        self.set_text_color(0, 0, 0)

    def h2(self, txt):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(55, 65, 81)
        self.ln(2)
        self.cell(0, 7, txt)
        self.ln(8)
        self.set_text_color(0, 0, 0)

    def p(self, txt):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(31, 41, 55)
        self.multi_cell(0, 6, txt)
        self.ln(4)

    def kv(self, label, value):
        self.set_fill_color(239, 246, 255)
        self.set_font("Helvetica", "B", 10)
        self.cell(65, 8, label, fill=True)
        self.set_font("Helvetica", "", 10)
        self.cell(0, 8, value, fill=True)
        self.ln(9)


pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

# COVER INFO
pdf.set_font("Helvetica", "B", 20)
pdf.set_text_color(15, 23, 42)
pdf.ln(8)
pdf.cell(0, 12, "TechVision AI", align="C")
pdf.ln(12)
pdf.set_font("Helvetica", "", 13)
pdf.set_text_color(71, 85, 105)
pdf.cell(0, 8, "Informe Estrategico de Inteligencia Artificial 2025", align="C")
pdf.ln(6)
pdf.set_font("Helvetica", "", 10)
pdf.cell(0, 6, "Enero 2025  |  Uso interno", align="C")
pdf.ln(16)
pdf.set_draw_color(37, 99, 235)
pdf.set_line_width(0.8)
pdf.line(30, pdf.get_y(), 180, pdf.get_y())
pdf.ln(14)
pdf.set_text_color(0, 0, 0)

# 1. RESUMEN EJECUTIVO
pdf.h1("1. Resumen Ejecutivo")
pdf.p("TechVision AI es una empresa espanola fundada en 2021 especializada en soluciones de inteligencia artificial para el sector empresarial. Durante 2024, la compania experimento un crecimiento del 142% en sus ingresos, alcanzando 8,3 millones de euros, impulsado por la demanda de soluciones de procesamiento de lenguaje natural y automatizacion de documentos.")
pdf.p("La empresa cuenta con 47 empleados, de los cuales el 68% son ingenieros y cientificos de datos. La mision es democratizar el acceso a la inteligencia artificial para empresas de mediano tamano que no cuentan con los recursos de las grandes corporaciones.")
pdf.p("La vision de TechVision AI es convertirnos en el referente europeo de IA aplicada para el sector PYME antes de 2027. Para lograrlo, la estrategia se basa en tres pilares: excelencia tecnica, facilidad de uso y soporte local en espanol.")

# 2. PRODUCTOS
pdf.h1("2. Productos y Servicios")
pdf.h2("2.1 DocAnalyzer Pro")
pdf.p("DocAnalyzer Pro es el producto principal. Se trata de una plataforma SaaS que permite subir documentos PDF, contratos, informes y manuales para hacerles preguntas en lenguaje natural. Utiliza arquitectura RAG (Retrieval-Augmented Generation) para indexar el contenido con embeddings semanticos y generar respuestas precisas con referencias al texto original.")
pdf.p("El precio es de 299 euros al mes para el plan basico (hasta 500 documentos) y 799 euros al mes para el plan empresarial con documentos ilimitados, SSO y API dedicada. Actualmente tiene 312 clientes activos y una tasa de retencion mensual del 94,2%.")

pdf.h2("2.2 AutoProcess RPA")
pdf.p("AutoProcess RPA es la solucion de automatizacion de procesos roboticos potenciada con IA. Permite automatizar flujos de trabajo repetitivos que involucran documentos no estructurados como facturas, albaranes y formularios. El tiempo promedio de implementacion es de 3 semanas, frente a las 12 semanas del sector.")

pdf.h2("2.3 InsightBot")
pdf.p("InsightBot es un asistente conversacional personalizable que las empresas pueden entrenar con su propio conocimiento interno: manuales, politicas, catalogo de productos y preguntas frecuentes. Se despliega como widget web o integrado en Slack y Microsoft Teams.")

# 3. MERCADO
pdf.add_page()
pdf.h1("3. Analisis del Mercado")
pdf.p("El mercado global de inteligencia artificial alcanzo los 196.600 millones de dolares en 2024 y se espera que llegue a 826.700 millones en 2030, con una tasa de crecimiento anual compuesta del 27,7%. El segmento de NLP es el de mayor crecimiento, representando el 31% del total.")
pdf.p("En Espana, el mercado de IA supera los 1.200 millones de euros y crece a un ritmo del 22% anual. El Gobierno espanol ha destinado 600 millones de euros a la adopcion de IA a traves del Plan Espana Digital 2026.")

pdf.h2("3.1 Tendencias clave 2025")
pdf.p("RAG (Retrieval-Augmented Generation): La arquitectura RAG se ha convertido en el estandar para sistemas de preguntas y respuestas sobre documentos. Combina la precision de los motores de busqueda con la capacidad generativa de los LLMs, ofreciendo respuestas fundamentadas y verificables.")
pdf.p("Modelos multimodales: La capacidad de procesar texto, imagenes y tablas dentro del mismo documento es la proxima frontera. TechVision AI tiene previsto integrar vision por computador en DocAnalyzer Pro durante el primer semestre de 2025.")
pdf.p("IA on-premise: Reducir la dependencia de APIs externas ejecutando modelos locales es una demanda creciente de clientes en sectores regulados como banca, salud y legal.")
pdf.p("Agentes autonomos: Los agentes de IA capaces de ejecutar tareas complejas de forma autonoma representan la siguiente generacion de automatizacion. Tenemos en desarrollo un prototipo denominado AgentFlow.")

# 4. FINANCIERO
pdf.h1("4. Resultados Financieros 2024")
pdf.kv("Ingresos totales:", "8.300.000 EUR (+142% vs 2023)")
pdf.kv("Ingresos recurrentes (ARR):", "6.100.000 EUR")
pdf.kv("EBITDA:", "1.240.000 EUR (margen 15%)")
pdf.kv("Clientes activos:", "312")
pdf.kv("Ticket medio anual:", "26.600 EUR")
pdf.kv("Churn mensual:", "5,8%")
pdf.kv("Empleados:", "47 (vs 19 en enero 2024)")
pdf.kv("Inversion en I+D:", "2.100.000 EUR (25% de ingresos)")
pdf.ln(4)
pdf.p("El crecimiento fue financiado mediante una ronda Serie A de 5 millones de euros cerrada en marzo de 2024, liderada por Kibo Ventures. La valoracion post-money fue de 28 millones de euros.")

# 5. EQUIPO
pdf.add_page()
pdf.h1("5. Equipo Directivo")
pdf.p("CEO y cofundador: Alejandro Ruiz Garcia. Doctor en Machine Learning por la UPM y ex-investigador en DeepMind Londres. Lidera la empresa desde su fundacion en 2021.")
pdf.p("CTO y cofundadora: Laura Mendez Vidal. Ingeniera de Telecomunicaciones por la UPC con 8 anos de experiencia en Google y Amazon Web Services. Responsable de la arquitectura tecnica de todos los productos.")
pdf.p("CPO: Daniel Ortega Blanco. MBA por IESE, anterior Product Director en Cabify. Lidera la estrategia de producto y experiencia de usuario.")
pdf.p("CFO: Carmen Delgado Santos. Licenciada en ADE por la UAM y ex-auditora en Deloitte. Incorporada en septiembre 2024 para preparar la empresa para la ronda Serie B.")

# 6. HOJA DE RUTA
pdf.h1("6. Hoja de Ruta Tecnologica 2025")
pdf.h2("Q1 2025 - Multimodalidad")
pdf.p("Integracion de vision por computador para procesar imagenes, graficos y tablas dentro de documentos PDF. Soporte para documentos escaneados mediante OCR de alta precision. Objetivo: aumentar la precision de extraccion del 78% actual al 94%.")

pdf.h2("Q2 2025 - On-Premise")
pdf.p("Lanzamiento de DocAnalyzer Private Cloud para clientes en sectores regulados. Utilizara modelos open-source ejecutados en la infraestructura del cliente. Precio objetivo: 2.400 euros al mes. Mercados: banca, seguros, salud y administracion publica.")

pdf.h2("Q3 2025 - AgentFlow Beta")
pdf.p("Lanzamiento en beta cerrada de AgentFlow, el sistema de agentes autonomos. Los agentes podran leer emails, extraer datos de documentos adjuntos, actualizar registros en CRM y generar informes automatizados sin intervencion humana.")

pdf.h2("Q4 2025 - Expansion Europa")
pdf.p("Apertura de oficina comercial en Portugal y Mexico. Contratacion de 15 nuevos empleados en ventas y soporte. Objetivo de ARR al cierre de 2025: 15 millones de euros.")

# 7. RIESGOS
pdf.h1("7. Riesgos y Mitigaciones")
pdf.p("Dependencia de OpenAI: El 89% de las llamadas de inferencia pasan por la API de OpenAI. Un cambio de precios o interrupcion podria afectar la operacion. Mitigacion: pruebas en curso con Google Gemini y Anthropic Claude como alternativas.")
pdf.p("Regulacion IA: El Reglamento Europeo de IA (AI Act) entrara en vigor en 2025. Hemos contratado un asesor legal especializado y estamos en proceso de certificacion.")
pdf.p("Competencia de Microsoft: La integracion de Copilot en Microsoft 365 podria reducir la demanda de soluciones especializadas. Nuestra ventaja: somos independientes del ecosistema, mas economicos y mas faciles de configurar para documentos especializados.")

# 8. CONCLUSIONES
pdf.add_page()
pdf.h1("8. Conclusiones")
pdf.p("El ejercicio 2024 ha sido transformador para TechVision AI. Hemos demostrado que existe un mercado solido en Espana para soluciones de IA aplicada a documentos empresariales y que nuestra propuesta de valor diferencial (facilidad de implementacion, soporte en espanol, precio competitivo) resuena con el mercado objetivo.")
pdf.p("Las bases tecnologicas estan sentadas. La arquitectura RAG que sustenta DocAnalyzer Pro es robusta, escalable y verificable. En 2025, el reto principal sera la expansion geografica y la incorporacion de capacidades multimodales.")
pdf.p("Agradecemos la confianza de nuestros inversores, clientes y equipo. Estamos convencidos de que la inteligencia artificial, bien aplicada, puede hacer a las empresas espanolas mas competitivas, eficientes y sostenibles.")

pdf.ln(10)
pdf.set_font("Helvetica", "B", 10)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 6, "Alejandro Ruiz Garcia  |  CEO TechVision AI  |  enero 2025", align="C")

pdf.output("docs/informe_techvision_ai_2025.pdf")
print("PDF generado: docs/informe_techvision_ai_2025.pdf")
