"""Genera 2 PDFs de demo adicionales para grabación de pantalla."""
from fpdf import FPDF
import os

os.makedirs("docs", exist_ok=True)


# ── helpers ────────────────────────────────────────────────────────────────

class Doc(FPDF):
    def __init__(self, header_txt):
        super().__init__()
        self._header_txt = header_txt

    def header(self):
        self.set_font("Helvetica", "B", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 8, self._header_txt, align="R")
        self.ln(3)
        self.set_draw_color(210, 210, 210)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(5)

    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica", "", 8)
        self.set_text_color(170, 170, 170)
        self.cell(0, 6, f"Página {self.page_no()}  |  Documento confidencial", align="C")

    def title_block(self, main, sub):
        self.set_font("Helvetica", "B", 18)
        self.set_text_color(15, 23, 42)
        self.ln(6)
        self.cell(0, 11, main, align="C"); self.ln(11)
        self.set_font("Helvetica", "", 11)
        self.set_text_color(80, 100, 130)
        self.cell(0, 7, sub, align="C"); self.ln(14)
        self.set_draw_color(37, 99, 235)
        self.set_line_width(0.7)
        self.line(30, self.get_y(), 180, self.get_y())
        self.ln(12)
        self.set_text_color(0, 0, 0)

    def h1(self, txt):
        self.set_font("Helvetica", "B", 12)
        self.set_text_color(30, 64, 175)
        self.ln(4)
        self.cell(0, 8, txt); self.ln(10)
        self.set_text_color(0, 0, 0)

    def h2(self, txt):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(55, 65, 81)
        self.ln(2)
        self.cell(0, 7, txt); self.ln(8)
        self.set_text_color(0, 0, 0)

    def p(self, txt):
        self.set_font("Helvetica", "", 10)
        self.set_text_color(31, 41, 55)
        self.multi_cell(0, 6, txt)
        self.ln(4)

    def kv(self, label, value, color=(239, 246, 255)):
        self.set_fill_color(*color)
        self.set_font("Helvetica", "B", 10)
        self.cell(55, 8, label, fill=True)
        self.set_font("Helvetica", "", 10)
        self.cell(0, 8, value, fill=True)
        self.ln(9)

    def clause(self, num, title, body):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(30, 64, 175)
        self.cell(0, 7, f"Cláusula {num}. - {title}"); self.ln(8)
        self.set_text_color(0, 0, 0)
        self.set_font("Helvetica", "", 10)
        self.multi_cell(0, 6, body)
        self.ln(5)


# ══════════════════════════════════════════════════════════════════════════════
# PDF 1 - Contrato de arrendamiento de oficina
# ══════════════════════════════════════════════════════════════════════════════

pdf = Doc("Contrato de Arrendamiento  |  Ref. ARR-2025-0047")
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()

pdf.title_block(
    "CONTRATO DE ARRENDAMIENTO DE LOCAL COMERCIAL",
    "Referencia: ARR-2025-0047  |  Madrid, 3 de marzo de 2025"
)

pdf.h1("DATOS DE LAS PARTES")
pdf.kv("ARRENDADOR:", "Inmobiliaria Solana Real Estate S.L.  -  CIF B-28451230")
pdf.kv("Representante:", "D. Francisco Solana Pérez (DNI 12345678-A)")
pdf.kv("Domicilio:", "Calle Serrano 45, 4.º D  -  28001 Madrid")
pdf.ln(3)
pdf.kv("ARRENDATARIO:", "TechVision AI S.L.  -  CIF B-31092817")
pdf.kv("Representante:", "D. Alejandro Ruiz García (DNI 87654321-B)")
pdf.kv("Domicilio:", "Paseo de la Castellana 200, 8.º  -  28046 Madrid")

pdf.h1("OBJETO Y CONDICIONES ECONÓMICAS")
pdf.kv("Inmueble:", "Local comercial, Paseo de la Castellana 200, planta 8.ª")
pdf.kv("Superficie:", "320 m² útiles + 2 plazas de garaje (nros. 14 y 15)")
pdf.kv("Uso:", "Exclusivamente oficinas y actividad empresarial tecnológica")
pdf.kv("Renta mensual:", "4.800 EUR/mes + IVA (21 %) = 5.808 EUR/mes total")
pdf.kv("Fianza:", "9.600 EUR (equivalente a 2 mensualidades)")
pdf.kv("Actualización:", "IPC anual, con referencia diciembre de cada año")

pdf.add_page()

pdf.h1("DURACIÓN Y PLAZOS")
pdf.kv("Inicio:", "1 de abril de 2025")
pdf.kv("Duración:", "3 años (hasta el 31 de marzo de 2028)")
pdf.kv("Prórroga:", "Automática por períodos anuales, salvo preaviso de 3 meses")
pdf.kv("Preaviso rescisión:", "90 días naturales antes del vencimiento")

pdf.h1("CLÁUSULAS PRINCIPALES")

pdf.clause(1, "Pago de la renta",
    "La renta se abonará mediante transferencia bancaria (IBAN ES12 0049 1234 5678 9012 3456) "
    "antes del día 5 de cada mes. El impago de dos mensualidades consecutivas faculta al "
    "arrendador para resolver el contrato con efectos inmediatos.")

pdf.clause(2, "Obras y mejoras",
    "El arrendatario podrá realizar obras de mejora previa autorización escrita del arrendador. "
    "Las obras de adecuación de red eléctrica y climatización aprobadas en anexo II quedan "
    "autorizadas con un presupuesto máximo de 18.000 EUR. Al término del contrato, el "
    "arrendatario podrá optar por revertir las obras o ceder las mejoras sin indemnización.")

pdf.clause(3, "Subarrendamiento",
    "Queda expresamente prohibido el subarrendamiento total o parcial sin consentimiento escrito "
    "del arrendador. La cesión del contrato junto con la transmisión de la totalidad del negocio "
    "requerirá notificación fehaciente con 30 días de antelación.")

pdf.clause(4, "Seguro obligatorio",
    "El arrendatario está obligado a mantener vigente durante toda la duración del contrato una "
    "póliza de seguro multirriesgo de contenido con coberturas mínimas de incendio, robo y "
    "responsabilidad civil por importe no inferior a 200.000 EUR. Copia de la póliza deberá "
    "entregarse al arrendador antes del 1 de abril de 2025.")

pdf.clause(5, "Resolución anticipada",
    "Transcurrido el primer año de vigencia, el arrendatario podrá resolver anticipadamente el "
    "contrato mediante preaviso de 90 días y abono de una penalización equivalente a 2 "
    "mensualidades de renta neta. Dicha penalización no será exigible si la resolución se produce "
    "por causa de fuerza mayor debidamente acreditada.")

pdf.add_page()

pdf.h1("SERVICIOS E INSTALACIONES INCLUIDOS")
pdf.p(
    "El precio de arrendamiento incluye los siguientes servicios: servicio de recepción en planta "
    "baja (lunes a viernes, 8:00-20:00), acceso al parking durante 24 horas los 365 días del año, "
    "uso de las salas de reuniones comunes (capacidad 8 y 20 personas) con reserva previa online, "
    "y mantenimiento de zonas comunes y ascensores. No están incluidos: consumo eléctrico "
    "(contador propio), internet (contrato directo con operador) y limpieza del local."
)

pdf.h1("FIANZA Y GARANTÍAS ADICIONALES")
pdf.p(
    "La fianza de 9.600 EUR ha sido depositada en la Comunidad de Madrid conforme a la Ley 29/1994 "
    "de Arrendamientos Urbanos. Adicionalmente, el arrendatario aporta como garantía complementaria "
    "un aval bancario de Banco Sabadell S.A. por importe de 14.400 EUR (equivalente a 3 "
    "mensualidades), con vigencia hasta el 30 de junio de 2028."
)

pdf.h1("FIRMA DE LAS PARTES")
pdf.ln(6)
pdf.set_font("Helvetica", "", 10)
pdf.set_text_color(50, 50, 50)
pdf.cell(95, 6, "EL ARRENDADOR")
pdf.cell(0, 6, "EL ARRENDATARIO")
pdf.ln(18)
pdf.cell(95, 6, "Francisco Solana Pérez")
pdf.cell(0, 6, "Alejandro Ruiz García")
pdf.ln(6)
pdf.cell(95, 6, "Inmobiliaria Solana Real Estate S.L.")
pdf.cell(0, 6, "TechVision AI S.L.")
pdf.ln(6)
pdf.set_font("Helvetica", "I", 9)
pdf.set_text_color(130, 130, 130)
pdf.cell(0, 6, "Firmado electrónicamente el 3 de marzo de 2025 mediante Signaturit (ref. SIG-2025-0047-ES)")

pdf.output("docs/contrato_arrendamiento_oficina_2025.pdf")
print("OK docs/contrato_arrendamiento_oficina_2025.pdf")


# ══════════════════════════════════════════════════════════════════════════════
# PDF 2 - Manual de usuario: DocAnalyzer Pro
# ══════════════════════════════════════════════════════════════════════════════

pdf2 = Doc("DocAnalyzer Pro  |  Manual de Usuario v2.4")
pdf2.set_auto_page_break(auto=True, margin=15)
pdf2.add_page()

pdf2.title_block(
    "DocAnalyzer Pro - Manual de Usuario",
    "Versión 2.4  |  Enero 2025  |  TechVision AI S.L."
)

pdf2.h1("1. ¿Qué es DocAnalyzer Pro?")
pdf2.p(
    "DocAnalyzer Pro es una plataforma SaaS de análisis inteligente de documentos basada en "
    "arquitectura RAG (Retrieval-Augmented Generation). Permite subir documentos en formato PDF "
    "y hacerles preguntas en lenguaje natural. El sistema localiza automáticamente los fragmentos "
    "relevantes y genera respuestas precisas con referencias al texto original."
)
pdf2.p(
    "Casos de uso principales: análisis de contratos, revisión de informes financieros, consulta "
    "de manuales técnicos, búsqueda en normativas y auditoría de documentación legal."
)

pdf2.h1("2. Planes y precios")
pdf2.kv("Plan Starter:",   "99 EUR/mes - hasta 100 documentos, 500 consultas/mes")
pdf2.kv("Plan Básico:",    "299 EUR/mes - hasta 500 documentos, 2.000 consultas/mes")
pdf2.kv("Plan Avanzado:",  "599 EUR/mes - hasta 2.000 documentos, 10.000 consultas/mes")
pdf2.kv("Plan Enterprise:","799 EUR/mes - documentos ilimitados, consultas ilimitadas, SSO, API dedicada")
pdf2.kv("Prueba gratuita:","14 días sin tarjeta de crédito, acceso completo al Plan Avanzado")
pdf2.p(
    "Todos los planes incluyen soporte por email. Los planes Avanzado y Enterprise incluyen "
    "soporte prioritario con SLA de respuesta inferior a 4 horas en días laborables."
)

pdf2.add_page()

pdf2.h1("3. Primeros pasos")
pdf2.h2("3.1 Registro y acceso")
pdf2.p(
    "Accede a app.docanalyzer.io y haz clic en 'Crear cuenta'. Introduce tu email corporativo "
    "y elige una contraseña de al menos 12 caracteres con una mayúscula, un número y un símbolo. "
    "Recibirás un email de verificación; confirma tu cuenta en las próximas 24 horas."
)

pdf2.h2("3.2 Subir tu primer documento")
pdf2.p(
    "En el panel principal, haz clic en 'Nuevo documento' o arrastra el PDF directamente al área "
    "de carga. El sistema admite archivos de hasta 50 MB. El procesamiento tarda entre 10 y 60 "
    "segundos según el tamaño. Una vez indexado, el documento aparecerá en verde en tu biblioteca."
)

pdf2.h2("3.3 Hacer tu primera pregunta")
pdf2.p(
    "Selecciona el documento o documentos sobre los que quieres consultar (puedes seleccionar "
    "varios a la vez). Escribe tu pregunta en el campo de texto y pulsa Enter o el botón 'Preguntar'. "
    "El sistema devuelve la respuesta en menos de 5 segundos junto con las referencias exactas "
    "al párrafo del documento del que extrae la información."
)

pdf2.h1("4. Funciones avanzadas")
pdf2.h2("4.1 Consultas multiDocumento")
pdf2.p(
    "Puedes seleccionar hasta 10 documentos simultáneamente y hacer preguntas que cruzan "
    "información entre ellos. Por ejemplo: '¿En qué contratos el precio supera 5.000 EUR?' "
    "o '¿Qué diferencias hay entre la versión 1 y la versión 2 del manual?'"
)

pdf2.h2("4.2 API REST")
pdf2.p(
    "Los planes Avanzado y Enterprise incluyen acceso a la API REST para integrar DocAnalyzer "
    "en tus propios sistemas. Endpoint base: https://api.docanalyzer.io/v2. Autenticación "
    "mediante Bearer token (header Authorization). Límite de rate: 60 peticiones/minuto en "
    "Plan Avanzado, sin límite en Enterprise."
)

pdf2.h2("4.3 Integración con Microsoft Teams y Slack")
pdf2.p(
    "Disponible en Plan Avanzado y Enterprise. El bot de Teams o Slack permite consultar "
    "documentos directamente desde el chat. Comando: /docanalyzer [pregunta]. La respuesta "
    "llega en el mismo hilo con las fuentes enlazadas."
)

pdf2.add_page()

pdf2.h1("5. Formatos compatibles")
pdf2.p(
    "La versión 2.4 es compatible con los siguientes formatos: PDF (nativo y escaneado con OCR), "
    "Word (.docx), Excel (.xlsx), PowerPoint (.pptx) y texto plano (.txt). Los archivos "
    "escaneados se procesan con el motor de OCR integrado (precisión superior al 98% en "
    "documentos con fuente legible). Los archivos protegidos con contraseña no son compatibles."
)

pdf2.h1("6. Seguridad y privacidad")
pdf2.kv("Cifrado en tránsito:", "TLS 1.3")
pdf2.kv("Cifrado en reposo:",   "AES-256")
pdf2.kv("Infraestructura:",     "AWS eu-west-1 (Irlanda) - datos en Europa")
pdf2.kv("Certificaciones:",     "ISO 27001, SOC 2 Type II, ENS (Esquema Nacional de Seguridad)")
pdf2.kv("Retención de datos:",  "Los documentos se eliminan 30 días tras cancelar la suscripción")
pdf2.kv("GDPR:",                "Cumplimiento total. DPA disponible bajo solicitud.")

pdf2.h1("7. Preguntas frecuentes")

pdf2.h2("¿Puede el sistema leer tablas y gráficos?")
pdf2.p(
    "Las tablas en PDF nativo se extraen correctamente. Los gráficos e imágenes se procesan con "
    "el módulo de visión (disponible desde v2.3). La precisión en tablas complejas es del 94%."
)

pdf2.h2("¿Cuántos documentos puedo subir?")
pdf2.p(
    "Depende del plan. El Plan Starter permite hasta 100 documentos activos. Puedes archivar "
    "documentos sin que cuenten contra el límite. Los documentos archivados siguen siendo "
    "consultables pero no en tiempo real."
)

pdf2.h2("¿Las respuestas pueden ser incorrectas?")
pdf2.p(
    "El sistema solo responde basándose en el contenido de los documentos cargados. Si la "
    "información no está en el documento, responde explícitamente que no la encuentra. "
    "La tasa de alucinaciones (respuestas inventadas) es inferior al 0,3% en nuestros tests."
)

pdf2.h2("¿Qué idiomas soporta?")
pdf2.p(
    "DocAnalyzer Pro soporta documentos y preguntas en español, inglés, francés, alemán, "
    "italiano y portugués. El idioma de respuesta se adapta automáticamente al idioma "
    "de la pregunta, independientemente del idioma del documento."
)

pdf2.h1("8. Soporte y contacto")
pdf2.kv("Email soporte:",   "soporte@docanalyzer.io")
pdf2.kv("Chat en vivo:",    "Disponible en app.docanalyzer.io (lunes a viernes, 9:00-18:00)")
pdf2.kv("Documentación:",   "docs.docanalyzer.io")
pdf2.kv("Estado del servicio:", "status.docanalyzer.io")
pdf2.kv("Teléfono:",        "+34 91 123 45 67 (Plan Enterprise exclusivamente)")

pdf2.output("docs/manual_docanalyzer_pro_v2.4.pdf")
print("OK docs/manual_docanalyzer_pro_v2.4.pdf")

print("\nPDFs listos en docs/")
