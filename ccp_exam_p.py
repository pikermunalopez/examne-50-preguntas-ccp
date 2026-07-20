"""
CCP Exam Prep — AACE Total Cost Management (TCM) Framework
Bilingual practice app: English (primary) / Español (secondary)

Run with:
    streamlit run ccp_exam_prep.py
"""

import random
import streamlit as st

# ----------------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(page_title="CCP Exam Prep | TCM Framework", page_icon="📐", layout="centered")

# ----------------------------------------------------------------------------
# QUESTION BANK
# ----------------------------------------------------------------------------
# type: "mcq" | "fill" | "sequence" | "numeric"
QUESTIONS = [
    # ---------------- MULTIPLE CHOICE ----------------
    {
        "id": "mcq1",
        "type": "mcq",
        "topic": "TCM Fundamentals",
        "en": {
            "q": "According to AACE's Constitution, Total Cost Management (TCM) is the effective application of professional and technical expertise to plan and control:",
            "options": [
                "Resources, costs, profitability, and risk",
                "Schedules, drawings, and permits only",
                "Contracts and legal disputes only",
                "Marketing and sales performance",
            ],
            "answer": 0,
            "explain": "TCM is defined as the effective application of professional and technical expertise to plan and control resources, costs, profitability, and risk (AACE Constitution).",
        },
        "es": {
            "q": "Según la Constitución de AACE, la Gestión de Costos Totales (TCM) es la aplicación efectiva de la pericia profesional y técnica para planificar y controlar:",
            "options": [
                "Recursos, costos, rentabilidad y riesgo",
                "Solo cronogramas, planos y permisos",
                "Solo contratos y disputas legales",
                "Marketing y desempeño de ventas",
            ],
            "answer": 0,
            "explain": "TCM se define como la aplicación efectiva de la pericia profesional y técnica para planificar y controlar recursos, costos, rentabilidad y riesgo.",
        },
    },
    {
        "id": "mcq2",
        "type": "mcq",
        "topic": "TCM Fundamentals",
        "en": {
            "q": "The TCM Framework has a balanced focus on four resource categories. Which of the following is NOT one of them?",
            "options": ["Materials", "People", "Time", "Equipment"],
            "answer": 3,
            "explain": "Figure 1.1-1 shows Materials, People, Time, and Money as the resource-focus categories — not Equipment as a standalone category.",
        },
        "es": {
            "q": "El Marco de TCM tiene un enfoque equilibrado en cuatro categorías de recursos. ¿Cuál de las siguientes NO es una de ellas?",
            "options": ["Materiales", "Personas", "Tiempo", "Equipos"],
            "answer": 3,
            "explain": "La Figura 1.1-1 muestra Materiales, Personas, Tiempo y Dinero como las categorías de enfoque de recursos, no 'Equipos' como categoría independiente.",
        },
    },
    {
        "id": "mcq3",
        "type": "mcq",
        "topic": "TCM Fundamentals",
        "en": {
            "q": "TCM integrates which three major fields of practice around cost engineering?",
            "options": [
                "Project Management, Resource Management, Management Accounting",
                "Human Resources, Marketing, Finance",
                "Legal, Procurement, Quality",
                "Safety, Environment, Sustainability",
            ],
            "answer": 0,
            "explain": "TCM provides links to Project Management, Resource Management, and Management Accounting, integrating them around cost engineering practice.",
        },
        "es": {
            "q": "¿Qué tres campos principales de práctica integra la TCM en torno a la ingeniería de costos?",
            "options": [
                "Gestión de Proyectos, Gestión de Recursos, Contabilidad de Gestión",
                "Recursos Humanos, Marketing, Finanzas",
                "Legal, Adquisiciones, Calidad",
                "Seguridad, Medio Ambiente, Sostenibilidad",
            ],
            "answer": 0,
            "explain": "La TCM enlaza la Gestión de Proyectos, la Gestión de Recursos y la Contabilidad de Gestión, integrándolas en torno a la ingeniería de costos.",
        },
    },
    {
        "id": "mcq4",
        "type": "mcq",
        "topic": "TCM Process Map",
        "en": {
            "q": "The two main cycles of the TCM Process Map, applying PDCA logic at different levels, are:",
            "options": [
                "Strategic Asset Management (SAM) and Project Control (PC)",
                "Design and Construction",
                "Budgeting and Forecasting",
                "Estimating and Scheduling",
            ],
            "answer": 0,
            "explain": "TCM articulates around two parallel cycles: Strategic Asset Management (portfolio/enterprise level) and Project Control (project execution level).",
        },
        "es": {
            "q": "Los dos ciclos principales del Mapa de Procesos de TCM, que aplican la lógica PDCA en distintos niveles, son:",
            "options": [
                "Gestión Estratégica de Activos (SAM) y Control de Proyectos (PC)",
                "Diseño y Construcción",
                "Presupuestación y Pronóstico",
                "Estimación y Programación",
            ],
            "answer": 0,
            "explain": "La TCM se articula en torno a dos ciclos paralelos: Gestión Estratégica de Activos (nivel cartera/empresa) y Control de Proyectos (nivel ejecución).",
        },
    },
    {
        "id": "mcq5",
        "type": "mcq",
        "topic": "Cost Estimate Classification",
        "en": {
            "q": "In AACE's cost estimate classification system, which class typically corresponds to the earliest, lowest-definition (concept screening) estimate?",
            "options": ["Class 1", "Class 3", "Class 5", "Class 0"],
            "answer": 2,
            "explain": "Class 5 estimates are the earliest, based on minimal project definition (concept screening); Class 1 is the most definitive, near a check estimate/bid.",
        },
        "es": {
            "q": "En el sistema de clasificación de estimados de costo de AACE, ¿qué clase corresponde típicamente al estimado más temprano y de menor definición (selección de concepto)?",
            "options": ["Clase 1", "Clase 3", "Clase 5", "Clase 0"],
            "answer": 2,
            "explain": "Los estimados Clase 5 son los más tempranos, con mínima definición del proyecto (selección de concepto); la Clase 1 es la más definitiva, cercana a un estimado de control/oferta.",
        },
    },
    # ---------------- FILL IN THE BLANK ----------------
    {
        "id": "fill1",
        "type": "fill",
        "topic": "TCM Fundamentals",
        "en": {
            "q": "A ______ is any unique physical or intellectual property of long-term or ongoing value to the enterprise (e.g., a building, a plant, or software).",
            "answers": ["strategic asset", "strategic assets"],
            "explain": "Strategic Asset: any unique physical or intellectual property of long-term or ongoing value to the enterprise (TCM Framework 1.4.6).",
        },
        "es": {
            "q": "Un ______ es cualquier propiedad física o intelectual única de valor duradero o continuo para la empresa (p. ej., un edificio, una planta o un software).",
            "answers": ["activo estrategico", "activo estratégico", "activos estrategicos", "activos estratégicos"],
            "explain": "Activo Estratégico: cualquier propiedad física o intelectual única de valor duradero o continuo para la empresa.",
        },
    },
    {
        "id": "fill2",
        "type": "fill",
        "topic": "TCM Process Map",
        "en": {
            "q": "The basic TCM process model is Plan, Do, Check, and Act — commonly known by the acronym ______.",
            "answers": ["pdca"],
            "explain": "PDCA (Plan-Do-Check-Act) is the Deming/Shewhart cycle underlying the entire TCM Framework.",
        },
        "es": {
            "q": "El modelo básico del proceso de TCM es Planificar, Hacer, Verificar y Actuar — conocido comúnmente por el acrónimo ______.",
            "answers": ["pdca"],
            "explain": "PDCA (Planificar-Hacer-Verificar-Actuar) es el ciclo de Deming/Shewhart que sustenta todo el Marco de TCM.",
        },
    },
    {
        "id": "fill3",
        "type": "fill",
        "topic": "TCM Fundamentals",
        "en": {
            "q": "AACE's primary terminology reference document is Recommended Practice 10S-90, titled 'Cost Engineering ______'.",
            "answers": ["terminology"],
            "explain": "Recommended Practice 10S-90, 'Cost Engineering Terminology', is AACE's primary terminology reference cited throughout the TCM Framework.",
        },
        "es": {
            "q": "El documento de referencia terminológica principal de AACE es la Práctica Recomendada 10S-90, titulada 'Terminología de Ingeniería de ______'.",
            "answers": ["costos", "costo"],
            "explain": "La Práctica Recomendada 10S-90, 'Terminología de Ingeniería de Costos', es la referencia terminológica principal de AACE.",
        },
    },
    {
        "id": "fill4",
        "type": "fill",
        "topic": "BoQ / Measurement",
        "en": {
            "q": "A Bill of ______ (BoQ) is a document that lists, in an ordered format, the quantities and descriptions of the items of work to be performed under a contract.",
            "answers": ["quantities", "quantity"],
            "explain": "A Bill of Quantities (BoQ) lists quantities and descriptions of work items in a structured, measurable format used for pricing and valuation.",
        },
        "es": {
            "q": "Un Presupuesto de ______ (BoQ) es un documento que enumera, en formato ordenado, las cantidades y descripciones de las partidas de obra a ejecutar bajo un contrato.",
            "answers": ["cantidades", "cantidad", "metrados"],
            "explain": "El Presupuesto de Cantidades (BoQ / Metrados) lista cantidades y descripciones de partidas en un formato estructurado y medible usado para valorización.",
        },
    },
    {
        "id": "fill5",
        "type": "fill",
        "topic": "EVM",
        "en": {
            "q": "In Earned Value Management, the Cost Performance Index (CPI) is calculated as BCWP divided by ______.",
            "answers": ["acwp", "actual cost", "actual cost of work performed"],
            "explain": "CPI = BCWP / ACWP (Earned Value / Actual Cost). A CPI below 1.0 indicates a cost overrun.",
        },
        "es": {
            "q": "En la Gestión del Valor Ganado, el Índice de Desempeño del Costo (CPI) se calcula como BCWP dividido entre ______.",
            "answers": ["acwp", "costo real", "costo real del trabajo realizado"],
            "explain": "CPI = BCWP / ACWP (Valor Ganado / Costo Real). Un CPI menor a 1.0 indica sobrecosto.",
        },
    },
    # ---------------- SEQUENCING ----------------
    {
        "id": "seq1",
        "type": "sequence",
        "topic": "PDCA Cycle",
        "en": {
            "q": "Put the Deming/Shewhart PDCA cycle steps in the correct order:",
            "items": ["Check", "Act", "Plan", "Do"],
            "correct_order": ["Plan", "Do", "Check", "Act"],
            "explain": "PDCA: Plan (set objectives/processes) → Do (implement/execute) → Check (measure vs. objectives) → Act (analyze variances, improve).",
        },
        "es": {
            "q": "Ordena correctamente los pasos del ciclo PDCA de Deming/Shewhart:",
            "items": ["Verificar", "Actuar", "Planificar", "Hacer"],
            "correct_order": ["Planificar", "Hacer", "Verificar", "Actuar"],
            "explain": "PDCA: Planificar (definir objetivos/procesos) → Hacer (implementar/ejecutar) → Verificar (medir vs. objetivos) → Actuar (analizar variaciones, mejorar).",
        },
    },
    {
        "id": "seq2",
        "type": "sequence",
        "topic": "SAM Process Cycle",
        "en": {
            "q": "Put the Strategic Asset Management (SAM) process cycle chapters in the correct order (Ch. 3-6):",
            "items": [
                "Strategic Asset Performance Assessment (Ch.6)",
                "Strategic Asset Planning (Ch.3)",
                "Strategic Asset Performance Measurement (Ch.5)",
                "Project Implementation (Ch.4)",
            ],
            "correct_order": [
                "Strategic Asset Planning (Ch.3)",
                "Project Implementation (Ch.4)",
                "Strategic Asset Performance Measurement (Ch.5)",
                "Strategic Asset Performance Assessment (Ch.6)",
            ],
            "explain": "SAM cycle: Strategic Asset Planning (3) → Project Implementation (4) → Performance Measurement (5) → Performance Assessment (6), then back to Planning.",
        },
        "es": {
            "q": "Ordena correctamente los capítulos del ciclo de proceso de Gestión Estratégica de Activos (SAM) (Cap. 3-6):",
            "items": [
                "Evaluación del Desempeño de Activos Estratégicos (Cap.6)",
                "Planificación Estratégica de Activos (Cap.3)",
                "Medición del Desempeño de Activos Estratégicos (Cap.5)",
                "Implementación de Proyectos (Cap.4)",
            ],
            "correct_order": [
                "Planificación Estratégica de Activos (Cap.3)",
                "Implementación de Proyectos (Cap.4)",
                "Medición del Desempeño de Activos Estratégicos (Cap.5)",
                "Evaluación del Desempeño de Activos Estratégicos (Cap.6)",
            ],
            "explain": "Ciclo SAM: Planificación Estratégica (3) → Implementación de Proyectos (4) → Medición del Desempeño (5) → Evaluación del Desempeño (6), y vuelve a Planificación.",
        },
    },
    {
        "id": "seq3",
        "type": "sequence",
        "topic": "Project Control (PC) Cycle",
        "en": {
            "q": "Put the Project Control (PC) process cycle chapters in the correct order (Ch. 7-10):",
            "items": [
                "Project Control Performance Assessment (Ch.10)",
                "Project Control Plan Implementation (Ch.8)",
                "Project Control Planning (Ch.7)",
                "Project Control Measurement (Ch.9)",
            ],
            "correct_order": [
                "Project Control Planning (Ch.7)",
                "Project Control Plan Implementation (Ch.8)",
                "Project Control Measurement (Ch.9)",
                "Project Control Performance Assessment (Ch.10)",
            ],
            "explain": "PC cycle: Project Control Planning (7) → Plan Implementation (8) → Measurement (9) → Performance Assessment (10), then back to Planning.",
        },
        "es": {
            "q": "Ordena correctamente los capítulos del ciclo de proceso de Control de Proyectos (PC) (Cap. 7-10):",
            "items": [
                "Evaluación del Desempeño del Control de Proyectos (Cap.10)",
                "Implementación del Plan de Control de Proyectos (Cap.8)",
                "Planificación del Control de Proyectos (Cap.7)",
                "Medición del Control de Proyectos (Cap.9)",
            ],
            "correct_order": [
                "Planificación del Control de Proyectos (Cap.7)",
                "Implementación del Plan de Control de Proyectos (Cap.8)",
                "Medición del Control de Proyectos (Cap.9)",
                "Evaluación del Desempeño del Control de Proyectos (Cap.10)",
            ],
            "explain": "Ciclo PC: Planificación (7) → Implementación del Plan (8) → Medición (9) → Evaluación del Desempeño (10), y vuelve a Planificación.",
        },
    },
    {
        "id": "seq4",
        "type": "sequence",
        "topic": "Cost Estimate Classification",
        "en": {
            "q": "Order the AACE cost estimate classes from EARLIEST/least defined to LATEST/most defined:",
            "items": ["Class 3", "Class 5", "Class 1", "Class 4"],
            "correct_order": ["Class 5", "Class 4", "Class 3", "Class 1"],
            "explain": "AACE classification runs from Class 5 (concept screening, least defined) down to Class 1 (check estimate/bid, most defined). Class 2 sits between 3 and 1.",
        },
        "es": {
            "q": "Ordena las clases de estimados de costo de AACE de la MÁS TEMPRANA/menos definida a la MÁS TARDÍA/más definida:",
            "items": ["Clase 3", "Clase 5", "Clase 1", "Clase 4"],
            "correct_order": ["Clase 5", "Clase 4", "Clase 3", "Clase 1"],
            "explain": "La clasificación de AACE va de Clase 5 (selección de concepto, menos definida) hasta Clase 1 (estimado de control/oferta, más definida). La Clase 2 se ubica entre 3 y 1.",
        },
    },
    # ---------------- NUMERIC ----------------
    {
        "id": "num1",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BCWS = $100,000, BCWP = $90,000, and ACWP = $95,000. Calculate the Cost Variance (CV = BCWP - ACWP).",
            "answer": -5000,
            "tolerance": 1,
            "unit": "$",
            "explain": "CV = BCWP - ACWP = 90,000 - 95,000 = -$5,000 (cost overrun; negative CV is unfavorable).",
        },
        "es": {
            "q": "Un proyecto tiene BCWS = $100,000, BCWP = $90,000 y ACWP = $95,000. Calcula la Variación de Costo (CV = BCWP - ACWP).",
            "answer": -5000,
            "tolerance": 1,
            "unit": "$",
            "explain": "CV = BCWP - ACWP = 90,000 - 95,000 = -$5,000 (sobrecosto; una CV negativa es desfavorable).",
        },
    },
    {
        "id": "num2",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "Using the same project (BCWS=$100,000, BCWP=$90,000, ACWP=$95,000), calculate the Schedule Performance Index (SPI = BCWP / BCWS). Round to 2 decimals.",
            "answer": 0.90,
            "tolerance": 0.01,
            "unit": "",
            "explain": "SPI = BCWP / BCWS = 90,000 / 100,000 = 0.90 (behind schedule; SPI < 1.0 is unfavorable).",
        },
        "es": {
            "q": "Con el mismo proyecto (BCWS=$100,000, BCWP=$90,000, ACWP=$95,000), calcula el Índice de Desempeño del Cronograma (SPI = BCWP / BCWS). Redondea a 2 decimales.",
            "answer": 0.90,
            "tolerance": 0.01,
            "unit": "",
            "explain": "SPI = BCWP / BCWS = 90,000 / 100,000 = 0.90 (atrasado respecto al cronograma; SPI < 1.0 es desfavorable).",
        },
    },
    {
        "id": "num3",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has a Budget at Completion (BAC) of $500,000 and a CPI of 0.80. Using EAC = BAC / CPI, calculate the Estimate at Completion (EAC).",
            "answer": 625000,
            "tolerance": 100,
            "unit": "$",
            "explain": "EAC = BAC / CPI = 500,000 / 0.80 = $625,000. This assumes the current cost performance trend continues for the remaining work.",
        },
        "es": {
            "q": "Un proyecto tiene un Presupuesto al Concluir (BAC) de $500,000 y un CPI de 0.80. Usando EAC = BAC / CPI, calcula el Estimado al Concluir (EAC).",
            "answer": 625000,
            "tolerance": 100,
            "unit": "$",
            "explain": "EAC = BAC / CPI = 500,000 / 0.80 = $625,000. Esto asume que la tendencia actual de desempeño de costo continúa para el trabajo restante.",
        },
    },
    {
        "id": "num4",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BAC = $500,000, ACWP (actual cost to date) = $300,000, and BCWP = $250,000. Calculate the To-Complete Performance Index (TCPI) using TCPI = (BAC - BCWP) / (BAC - ACWP). Round to 2 decimals.",
            "answer": 1.25,
            "tolerance": 0.01,
            "unit": "",
            "explain": "TCPI = (BAC - BCWP) / (BAC - ACWP) = (500,000 - 250,000) / (500,000 - 300,000) = 250,000 / 200,000 = 1.25. The team must perform 25% more efficiently than planned to hit BAC.",
        },
        "es": {
            "q": "Un proyecto tiene BAC = $500,000, ACWP (costo real acumulado) = $300,000 y BCWP = $250,000. Calcula el Índice de Desempeño por Completar (TCPI) usando TCPI = (BAC - BCWP) / (BAC - ACWP). Redondea a 2 decimales.",
            "answer": 1.25,
            "tolerance": 0.01,
            "unit": "",
            "explain": "TCPI = (BAC - BCWP) / (BAC - ACWP) = (500,000 - 250,000) / (500,000 - 300,000) = 250,000 / 200,000 = 1.25. El equipo debe rendir 25% más eficientemente que lo planificado para alcanzar el BAC.",
        },
    },
    {
        "id": "num5",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project's CPI is 1.10 and SPI is 0.95. If BAC = $2,000,000, calculate EAC using EAC = BAC / (CPI x SPI). Round to the nearest dollar.",
            "answer": 1912046,
            "tolerance": 2000,
            "unit": "$",
            "explain": "EAC = BAC / (CPI x SPI) = 2,000,000 / (1.10 x 0.95) = 2,000,000 / 1.045 ≈ $1,913,876 (composite index formula, weighting both cost and schedule performance).",
        },
        "es": {
            "q": "El CPI de un proyecto es 1.10 y el SPI es 0.95. Si BAC = $2,000,000, calcula el EAC usando EAC = BAC / (CPI x SPI). Redondea al dólar más cercano.",
            "answer": 1912046,
            "tolerance": 2000,
            "unit": "$",
            "explain": "EAC = BAC / (CPI x SPI) = 2,000,000 / (1.10 x 0.95) = 2,000,000 / 1.045 ≈ $1,913,876 (fórmula de índice compuesto, ponderando desempeño de costo y cronograma).",
        },
    },
    # ---------------- MORE MULTIPLE CHOICE ----------------
    {
        "id": "mcq6",
        "type": "mcq",
        "topic": "Cost Estimate Classification",
        "en": {
            "q": "Which AACE estimate class is typically prepared for control purposes and to support full project funding/budget authorization?",
            "options": ["Class 5", "Class 4", "Class 2", "Class 1"],
            "answer": 2,
            "explain": "Class 2 estimates (control/bid estimates territory approaching definitive) are commonly used to support budget authorization or funding approval, with tighter accuracy ranges than Class 3-5.",
        },
        "es": {
            "q": "¿Qué clase de estimado de AACE se prepara típicamente para fines de control y para respaldar la autorización total de financiamiento/presupuesto del proyecto?",
            "options": ["Clase 5", "Clase 4", "Clase 2", "Clase 1"],
            "answer": 2,
            "explain": "Los estimados Clase 2 (cercanos a definitivos) se usan comúnmente para respaldar la autorización de presupuesto o financiamiento, con rangos de precisión más ajustados que las Clases 3-5.",
        },
    },
    {
        "id": "mcq7",
        "type": "mcq",
        "topic": "Risk Management",
        "en": {
            "q": "Which of the following best completes the Risk Management process map sequence: Risk Planning → Risk Assessment → ______ → Risk Control?",
            "options": ["Risk Treatment", "Risk Financing", "Risk Auditing", "Risk Reporting"],
            "answer": 0,
            "explain": "The TCM Risk Management process map flows: Risk Planning → Risk Assessment → Risk Treatment → Risk Control.",
        },
        "es": {
            "q": "¿Cuál de las siguientes completa mejor la secuencia del mapa de proceso de Gestión de Riesgos: Planificación de Riesgos → Evaluación de Riesgos → ______ → Control de Riesgos?",
            "options": ["Tratamiento de Riesgos", "Financiamiento de Riesgos", "Auditoría de Riesgos", "Reporte de Riesgos"],
            "answer": 0,
            "explain": "El mapa de proceso de Gestión de Riesgos de TCM fluye: Planificación → Evaluación → Tratamiento → Control de Riesgos.",
        },
    },
    {
        "id": "mcq8",
        "type": "mcq",
        "topic": "Value Analysis and Engineering",
        "en": {
            "q": "Value Analysis / Value Engineering (VA/VE) is best described as a systematic process to improve project value primarily by:",
            "options": [
                "Analyzing function relative to cost to eliminate unnecessary cost without sacrificing required performance",
                "Cutting scope arbitrarily to reduce budget",
                "Increasing contingency to cover uncertainty",
                "Extending schedule to reduce resource costs",
            ],
            "answer": 0,
            "explain": "VA/VE systematically analyzes the function(s) of an item relative to its cost, seeking to eliminate unnecessary cost while preserving or improving required performance and quality.",
        },
        "es": {
            "q": "El Análisis de Valor / Ingeniería de Valor (VA/VE) se describe mejor como un proceso sistemático para mejorar el valor del proyecto, principalmente mediante:",
            "options": [
                "Analizar la función en relación al costo para eliminar costos innecesarios sin sacrificar el desempeño requerido",
                "Recortar el alcance arbitrariamente para reducir el presupuesto",
                "Aumentar la contingencia para cubrir la incertidumbre",
                "Extender el cronograma para reducir costos de recursos",
            ],
            "answer": 0,
            "explain": "VA/VE analiza sistemáticamente la(s) función(es) de un elemento en relación con su costo, buscando eliminar costos innecesarios preservando o mejorando el desempeño y calidad requeridos.",
        },
    },
    {
        "id": "mcq9",
        "type": "mcq",
        "topic": "EVM",
        "en": {
            "q": "In Earned Value Management terminology, BCWS (Budgeted Cost of Work Scheduled) is also referred to as:",
            "options": ["Planned Value (PV)", "Actual Cost (AC)", "Earned Value (EV)", "Budget at Completion (BAC)"],
            "answer": 0,
            "explain": "BCWS = Planned Value (PV): the authorized budget assigned to scheduled work.",
        },
        "es": {
            "q": "En terminología de Gestión del Valor Ganado, BCWS (Costo Presupuestado del Trabajo Programado) también se conoce como:",
            "options": ["Valor Planificado (PV)", "Costo Real (AC)", "Valor Ganado (EV)", "Presupuesto al Concluir (BAC)"],
            "answer": 0,
            "explain": "BCWS = Valor Planificado (PV): el presupuesto autorizado asignado al trabajo programado.",
        },
    },
    {
        "id": "mcq10",
        "type": "mcq",
        "topic": "EVM",
        "en": {
            "q": "BCWP (Budgeted Cost of Work Performed) is also referred to as:",
            "options": ["Actual Cost (AC)", "Earned Value (EV)", "Planned Value (PV)", "Estimate to Complete (ETC)"],
            "answer": 1,
            "explain": "BCWP = Earned Value (EV): the budgeted value of work actually completed.",
        },
        "es": {
            "q": "BCWP (Costo Presupuestado del Trabajo Realizado) también se conoce como:",
            "options": ["Costo Real (AC)", "Valor Ganado (EV)", "Valor Planificado (PV)", "Estimado para Completar (ETC)"],
            "answer": 1,
            "explain": "BCWP = Valor Ganado (EV): el valor presupuestado del trabajo realmente completado.",
        },
    },
    {
        "id": "mcq11",
        "type": "mcq",
        "topic": "EVM",
        "en": {
            "q": "ACWP (Actual Cost of Work Performed) is also referred to as:",
            "options": ["Planned Value (PV)", "Earned Value (EV)", "Actual Cost (AC)", "Variance at Completion (VAC)"],
            "answer": 2,
            "explain": "ACWP = Actual Cost (AC): the realized cost incurred for the work actually performed.",
        },
        "es": {
            "q": "ACWP (Costo Real del Trabajo Realizado) también se conoce como:",
            "options": ["Valor Planificado (PV)", "Valor Ganado (EV)", "Costo Real (AC)", "Variación al Concluir (VAC)"],
            "answer": 2,
            "explain": "ACWP = Costo Real (AC): el costo real incurrido por el trabajo realmente ejecutado.",
        },
    },
    {
        "id": "mcq12",
        "type": "mcq",
        "topic": "Project Control Plan Implementation",
        "en": {
            "q": "In TCM, a Control Account is best described as:",
            "options": [
                "The point where scope, budget, and schedule are integrated and performance is measured",
                "A subcontractor's bank account for petty cash",
                "A single line item in an accounting general ledger only",
                "A quality inspection checklist",
            ],
            "answer": 0,
            "explain": "A control account is a management control point where scope, schedule, and budget are integrated for measuring and reporting performance (Chapter 8, Project Control Plan Implementation).",
        },
        "es": {
            "q": "En TCM, una Cuenta de Control se describe mejor como:",
            "options": [
                "El punto donde se integran alcance, presupuesto y cronograma, y se mide el desempeño",
                "Una cuenta bancaria del subcontratista para caja chica",
                "Solo una línea del libro mayor contable",
                "Una lista de verificación de inspección de calidad",
            ],
            "answer": 0,
            "explain": "Una cuenta de control es un punto de control de gestión donde se integran alcance, cronograma y presupuesto para medir y reportar el desempeño (Capítulo 8).",
        },
    },
    {
        "id": "mcq13",
        "type": "mcq",
        "topic": "Change Management",
        "en": {
            "q": "In TCM terminology, a potential future variance that has been identified but not yet confirmed or approved as a formal change is best described as a:",
            "options": ["Trend", "Change order", "Claim", "Contingency drawdown"],
            "answer": 0,
            "explain": "A 'trend' in TCM/change management is an identified deviation or potential future variance being tracked before it becomes a confirmed change, claim, or corrective action.",
        },
        "es": {
            "q": "En terminología de TCM, una posible variación futura que ha sido identificada pero aún no confirmada ni aprobada como un cambio formal se describe mejor como:",
            "options": ["Tendencia (Trend)", "Orden de cambio", "Reclamo", "Consumo de contingencia"],
            "answer": 0,
            "explain": "Una 'tendencia' (trend) en TCM/gestión de cambios es una desviación identificada o posible variación futura que se monitorea antes de convertirse en un cambio confirmado, reclamo o acción correctiva.",
        },
    },
    # ---------------- MORE FILL IN THE BLANK ----------------
    {
        "id": "fill6",
        "type": "fill",
        "topic": "EVM",
        "en": {
            "q": "The Schedule Variance (SV) is calculated as BCWP minus ______.",
            "answers": ["bcws", "planned value", "pv"],
            "explain": "SV = BCWP - BCWS (Earned Value minus Planned Value). A negative SV indicates the project is behind schedule.",
        },
        "es": {
            "q": "La Variación de Cronograma (SV) se calcula como BCWP menos ______.",
            "answers": ["bcws", "valor planificado", "pv"],
            "explain": "SV = BCWP - BCWS (Valor Ganado menos Valor Planificado). Una SV negativa indica que el proyecto está atrasado.",
        },
    },
    {
        "id": "fill7",
        "type": "fill",
        "topic": "EVM",
        "en": {
            "q": "The Variance at Completion (VAC) is calculated as BAC minus ______.",
            "answers": ["eac"],
            "explain": "VAC = BAC - EAC. A positive VAC means the project is projected to finish under budget.",
        },
        "es": {
            "q": "La Variación al Concluir (VAC) se calcula como BAC menos ______.",
            "answers": ["eac"],
            "explain": "VAC = BAC - EAC. Una VAC positiva significa que se proyecta terminar el proyecto por debajo del presupuesto.",
        },
    },
    {
        "id": "fill8",
        "type": "fill",
        "topic": "Cost Estimate Classification",
        "en": {
            "q": "In the AACE classification system, a Class 1 estimate is also known as a 'Check Estimate' or '______' estimate, typically prepared from a complete design for bidding or contract award.",
            "answers": ["bid"],
            "explain": "Class 1 estimates are the most definitive, often called 'Check Estimate/Bid' estimates, based on essentially complete engineering and design.",
        },
        "es": {
            "q": "En el sistema de clasificación de AACE, un estimado Clase 1 también se conoce como 'Estimado de Control' o estimado de '______', típicamente elaborado a partir de un diseño completo para licitación u otorgamiento de contrato.",
            "answers": ["oferta", "licitacion", "licitación"],
            "explain": "Los estimados Clase 1 son los más definitivos, a menudo llamados 'Estimado de Control/Oferta', basados en ingeniería y diseño esencialmente completos.",
        },
    },
    {
        "id": "fill9",
        "type": "fill",
        "topic": "Risk Management",
        "en": {
            "q": "In risk analysis, risk exposure is generally expressed as probability of occurrence multiplied by ______.",
            "answers": ["impact", "consequence", "consequences"],
            "explain": "Risk exposure = Probability x Impact (consequence). This is the basis for probability-impact matrices used in qualitative risk assessment.",
        },
        "es": {
            "q": "En el análisis de riesgos, la exposición al riesgo se expresa generalmente como probabilidad de ocurrencia multiplicada por ______.",
            "answers": ["impacto", "consecuencia", "consecuencias"],
            "explain": "Exposición al riesgo = Probabilidad x Impacto (consecuencia). Es la base de las matrices de probabilidad-impacto usadas en la evaluación cualitativa de riesgos.",
        },
    },
    {
        "id": "fill10",
        "type": "fill",
        "topic": "Schedule Planning and Development",
        "en": {
            "q": "The ______ Path is the longest sequence of logically connected, dependent activities in a schedule network, which determines the minimum overall project duration.",
            "answers": ["critical"],
            "explain": "The Critical Path is the longest path of dependent activities through the network; any delay on it directly delays the project finish date.",
        },
        "es": {
            "q": "La Ruta ______ es la secuencia más larga de actividades dependientes y lógicamente conectadas en una red de cronograma, la cual determina la duración mínima total del proyecto.",
            "answers": ["critica", "crítica"],
            "explain": "La Ruta Crítica es la ruta más larga de actividades dependientes en la red; cualquier retraso en ella retrasa directamente la fecha de fin del proyecto.",
        },
    },
    {
        "id": "fill11",
        "type": "fill",
        "topic": "Project Scope and Execution Strategy",
        "en": {
            "q": "A Work Breakdown Structure (______) is a hierarchical decomposition of the total scope of work to be carried out by the project team.",
            "answers": ["wbs"],
            "explain": "The WBS (Work Breakdown Structure) hierarchically decomposes total project scope into manageable work packages.",
        },
        "es": {
            "q": "Una Estructura de Desglose de Trabajo (______) es una descomposición jerárquica del alcance total del trabajo a realizar por el equipo del proyecto.",
            "answers": ["wbs", "edt"],
            "explain": "La EDT/WBS (Estructura de Desglose de Trabajo) descompone jerárquicamente el alcance total del proyecto en paquetes de trabajo manejables.",
        },
    },
    {
        "id": "fill12",
        "type": "fill",
        "topic": "Enabling Processes",
        "en": {
            "q": "In TCM's enabling processes (Chapter 11), the practice area concerned with ISO 9000 standards and continuous improvement is called ______ Management.",
            "answers": ["quality"],
            "explain": "Quality and Quality Management (TCM Section 11.4) addresses quality policy, standards, planning, and QA/QC — closely tied to ISO 9000.",
        },
        "es": {
            "q": "En los procesos habilitadores de TCM (Capítulo 11), el área de práctica relacionada con las normas ISO 9000 y la mejora continua se llama Gestión de la ______.",
            "answers": ["calidad"],
            "explain": "Gestión de la Calidad (Sección 11.4 de TCM) aborda la política de calidad, normas, planificación y QA/QC — estrechamente ligada a ISO 9000.",
        },
    },
    {
        "id": "fill13",
        "type": "fill",
        "topic": "EVM",
        "en": {
            "q": "The acronym EAC stands for Estimate ______ Completion.",
            "answers": ["at"],
            "explain": "EAC = Estimate At Completion, the projected total cost of the project based on current performance.",
        },
        "es": {
            "q": "El acrónimo EAC significa Estimado ______ Concluir.",
            "answers": ["al", "a"],
            "explain": "EAC = Estimado Al Concluir, el costo total proyectado del proyecto con base en el desempeño actual.",
        },
    },
    # ---------------- MORE SEQUENCING ----------------
    {
        "id": "seq5",
        "type": "sequence",
        "topic": "Cost Estimating and Budgeting",
        "en": {
            "q": "Order the steps of the Cost Estimating and Budgeting process map correctly:",
            "items": [
                "Price the Cost Estimate",
                "Quantify Scope Content (Take-off)",
                "Budget Costs",
                "Cost the Scope Content",
            ],
            "correct_order": [
                "Quantify Scope Content (Take-off)",
                "Cost the Scope Content",
                "Price the Cost Estimate",
                "Budget Costs",
            ],
            "explain": "Section 7.3.2: Quantify Scope Content (take-off) → Cost the Scope Content → Price the Cost Estimate → Budget Costs.",
        },
        "es": {
            "q": "Ordena correctamente los pasos del mapa de proceso de Estimación y Presupuestación de Costos:",
            "items": [
                "Fijar el Precio del Estimado de Costo",
                "Cuantificar el Contenido del Alcance (Metrados)",
                "Presupuestar los Costos",
                "Costear el Contenido del Alcance",
            ],
            "correct_order": [
                "Cuantificar el Contenido del Alcance (Metrados)",
                "Costear el Contenido del Alcance",
                "Fijar el Precio del Estimado de Costo",
                "Presupuestar los Costos",
            ],
            "explain": "Sección 7.3.2: Cuantificar el Alcance (metrados) → Costear el Alcance → Fijar el Precio del Estimado → Presupuestar los Costos.",
        },
    },
    {
        "id": "seq6",
        "type": "sequence",
        "topic": "Risk Management",
        "en": {
            "q": "Order the Risk Management process map steps correctly:",
            "items": ["Risk Control", "Risk Treatment", "Risk Planning", "Risk Assessment"],
            "correct_order": ["Risk Planning", "Risk Assessment", "Risk Treatment", "Risk Control"],
            "explain": "Section 7.6.2: Risk Planning → Risk Assessment → Risk Treatment → Risk Control.",
        },
        "es": {
            "q": "Ordena correctamente los pasos del mapa de proceso de Gestión de Riesgos:",
            "items": ["Control de Riesgos", "Tratamiento de Riesgos", "Planificación de Riesgos", "Evaluación de Riesgos"],
            "correct_order": ["Planificación de Riesgos", "Evaluación de Riesgos", "Tratamiento de Riesgos", "Control de Riesgos"],
            "explain": "Sección 7.6.2: Planificación de Riesgos → Evaluación de Riesgos → Tratamiento de Riesgos → Control de Riesgos.",
        },
    },
    {
        "id": "seq7",
        "type": "sequence",
        "topic": "Progress and Performance Measurement",
        "en": {
            "q": "Order these steps of the Progress and Performance Measurement process correctly:",
            "items": [
                "Track Resources",
                "Initiate Progress and Performance Measurement",
                "Status the Schedule",
                "Measure Physical Progress",
            ],
            "correct_order": [
                "Initiate Progress and Performance Measurement",
                "Measure Physical Progress",
                "Track Resources",
                "Status the Schedule",
            ],
            "explain": "Section 9.2.2: Initiate Progress and Performance Measurement → Measure Physical Progress → Track Resources → Status the Schedule.",
        },
        "es": {
            "q": "Ordena correctamente estos pasos del proceso de Medición de Avance y Desempeño:",
            "items": [
                "Rastrear Recursos",
                "Iniciar la Medición de Avance y Desempeño",
                "Actualizar el Estado del Cronograma",
                "Medir el Avance Físico",
            ],
            "correct_order": [
                "Iniciar la Medición de Avance y Desempeño",
                "Medir el Avance Físico",
                "Rastrear Recursos",
                "Actualizar el Estado del Cronograma",
            ],
            "explain": "Sección 9.2.2: Iniciar la Medición → Medir el Avance Físico → Rastrear Recursos → Actualizar el Estado del Cronograma.",
        },
    },
    {
        "id": "seq8",
        "type": "sequence",
        "topic": "Change Management",
        "en": {
            "q": "Order these steps of the Change Management process correctly:",
            "items": [
                "Assess Impact",
                "Identify Deviations, Variances, and Change",
                "Make and Track Disposition",
                "Analyze Variance",
            ],
            "correct_order": [
                "Identify Deviations, Variances, and Change",
                "Analyze Variance",
                "Assess Impact",
                "Make and Track Disposition",
            ],
            "explain": "Section 10.3.2: Identify Deviations/Variances/Change → Analyze Variance → Assess Impact → Make and Track Disposition.",
        },
        "es": {
            "q": "Ordena correctamente estos pasos del proceso de Gestión de Cambios:",
            "items": [
                "Evaluar el Impacto",
                "Identificar Desviaciones, Variaciones y Cambios",
                "Disponer y Rastrear la Decisión",
                "Analizar la Variación",
            ],
            "correct_order": [
                "Identificar Desviaciones, Variaciones y Cambios",
                "Analizar la Variación",
                "Evaluar el Impacto",
                "Disponer y Rastrear la Decisión",
            ],
            "explain": "Sección 10.3.2: Identificar Desviaciones/Variaciones/Cambios → Analizar la Variación → Evaluar el Impacto → Disponer y Rastrear la Decisión.",
        },
    },
    {
        "id": "seq9",
        "type": "sequence",
        "topic": "Forecasting",
        "en": {
            "q": "Order these steps of the Forecasting process correctly:",
            "items": [
                "Prepare or Update Forecast",
                "Assess Remaining Scope of Work",
                "Establish and Report Forecast",
                "Identify Plan Alternatives",
            ],
            "correct_order": [
                "Assess Remaining Scope of Work",
                "Identify Plan Alternatives",
                "Prepare or Update Forecast",
                "Establish and Report Forecast",
            ],
            "explain": "Section 10.2.2: Assess Remaining Scope of Work → Identify Plan Alternatives → Prepare or Update Forecast → Establish and Report Forecast.",
        },
        "es": {
            "q": "Ordena correctamente estos pasos del proceso de Pronóstico (Forecasting):",
            "items": [
                "Preparar o Actualizar el Pronóstico",
                "Evaluar el Alcance Restante del Trabajo",
                "Establecer y Reportar el Pronóstico",
                "Identificar Alternativas de Plan",
            ],
            "correct_order": [
                "Evaluar el Alcance Restante del Trabajo",
                "Identificar Alternativas de Plan",
                "Preparar o Actualizar el Pronóstico",
                "Establecer y Reportar el Pronóstico",
            ],
            "explain": "Sección 10.2.2: Evaluar el Alcance Restante → Identificar Alternativas → Preparar/Actualizar el Pronóstico → Establecer y Reportar el Pronóstico.",
        },
    },
    {
        "id": "seq10",
        "type": "sequence",
        "topic": "Investment Decision Making",
        "en": {
            "q": "Order these steps of the Investment Decision Making process correctly:",
            "items": [
                "Agreement",
                "Develop Deterministic Decision Models",
                "Implementation",
                "Evaluation",
            ],
            "correct_order": [
                "Develop Deterministic Decision Models",
                "Evaluation",
                "Agreement",
                "Implementation",
            ],
            "explain": "Section 3.3.2: Develop Deterministic Decision Models → Evaluation → Agreement → Implementation.",
        },
        "es": {
            "q": "Ordena correctamente estos pasos del proceso de Toma de Decisiones de Inversión:",
            "items": [
                "Acuerdo",
                "Desarrollar Modelos de Decisión Determinísticos",
                "Implementación",
                "Evaluación",
            ],
            "correct_order": [
                "Desarrollar Modelos de Decisión Determinísticos",
                "Evaluación",
                "Acuerdo",
                "Implementación",
            ],
            "explain": "Sección 3.3.2: Desarrollar Modelos de Decisión Determinísticos → Evaluación → Acuerdo → Implementación.",
        },
    },
    # ---------------- MORE NUMERIC ----------------
    {
        "id": "num6",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BAC = $800,000, ACWP = $350,000, and BCWP = $400,000. Calculate EAC using EAC = ACWP + (BAC - BCWP) — the formula assuming remaining work proceeds at the originally budgeted rate.",
            "answer": 750000,
            "tolerance": 100,
            "unit": "$",
            "explain": "EAC = ACWP + (BAC - BCWP) = 350,000 + (800,000 - 400,000) = 350,000 + 400,000 = $750,000.",
        },
        "es": {
            "q": "Un proyecto tiene BAC = $800,000, ACWP = $350,000 y BCWP = $400,000. Calcula el EAC usando EAC = ACWP + (BAC - BCWP), la fórmula que asume que el trabajo restante procede a la tasa originalmente presupuestada.",
            "answer": 750000,
            "tolerance": 100,
            "unit": "$",
            "explain": "EAC = ACWP + (BAC - BCWP) = 350,000 + (800,000 - 400,000) = 350,000 + 400,000 = $750,000.",
        },
    },
    {
        "id": "num7",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project's EAC = $750,000 and ACWP to date = $350,000. Calculate the Estimate to Complete (ETC = EAC - ACWP).",
            "answer": 400000,
            "tolerance": 100,
            "unit": "$",
            "explain": "ETC = EAC - ACWP = 750,000 - 350,000 = $400,000 (the projected cost of remaining work).",
        },
        "es": {
            "q": "El EAC de un proyecto es $750,000 y el ACWP acumulado es $350,000. Calcula el Estimado para Completar (ETC = EAC - ACWP).",
            "answer": 400000,
            "tolerance": 100,
            "unit": "$",
            "explain": "ETC = EAC - ACWP = 750,000 - 350,000 = $400,000 (el costo proyectado del trabajo restante).",
        },
    },
    {
        "id": "num8",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BAC = $800,000 and a projected EAC = $750,000. Calculate the Variance at Completion (VAC = BAC - EAC).",
            "answer": 50000,
            "tolerance": 100,
            "unit": "$",
            "explain": "VAC = BAC - EAC = 800,000 - 750,000 = $50,000. A positive VAC means the project is trending to finish under budget.",
        },
        "es": {
            "q": "Un proyecto tiene BAC = $800,000 y un EAC proyectado de $750,000. Calcula la Variación al Concluir (VAC = BAC - EAC).",
            "answer": 50000,
            "tolerance": 100,
            "unit": "$",
            "explain": "VAC = BAC - EAC = 800,000 - 750,000 = $50,000. Una VAC positiva indica que el proyecto tiende a terminar por debajo del presupuesto.",
        },
    },
    {
        "id": "num9",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BCWP = $400,000 and ACWP = $350,000. Calculate the Cost Performance Index (CPI = BCWP / ACWP). Round to 2 decimals.",
            "answer": 1.14,
            "tolerance": 0.01,
            "unit": "",
            "explain": "CPI = BCWP / ACWP = 400,000 / 350,000 = 1.1428... ≈ 1.14 (favorable — spending less than earned).",
        },
        "es": {
            "q": "Un proyecto tiene BCWP = $400,000 y ACWP = $350,000. Calcula el Índice de Desempeño del Costo (CPI = BCWP / ACWP). Redondea a 2 decimales.",
            "answer": 1.14,
            "tolerance": 0.01,
            "unit": "",
            "explain": "CPI = BCWP / ACWP = 400,000 / 350,000 = 1.1428... ≈ 1.14 (favorable — se gasta menos de lo ganado).",
        },
    },
    {
        "id": "num10",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BCWP = $400,000 and BCWS = $450,000. Calculate the Schedule Performance Index (SPI = BCWP / BCWS). Round to 2 decimals.",
            "answer": 0.89,
            "tolerance": 0.01,
            "unit": "",
            "explain": "SPI = BCWP / BCWS = 400,000 / 450,000 = 0.8888... ≈ 0.89 (behind schedule).",
        },
        "es": {
            "q": "Un proyecto tiene BCWP = $400,000 y BCWS = $450,000. Calcula el Índice de Desempeño del Cronograma (SPI = BCWP / BCWS). Redondea a 2 decimales.",
            "answer": 0.89,
            "tolerance": 0.01,
            "unit": "",
            "explain": "SPI = BCWP / BCWS = 400,000 / 450,000 = 0.8888... ≈ 0.89 (atrasado respecto al cronograma).",
        },
    },
    {
        "id": "num11",
        "type": "numeric",
        "topic": "Cost Estimating and Budgeting",
        "en": {
            "q": "A base cost estimate is $1,200,000. Management applies a 15% contingency. Calculate the total budget including contingency.",
            "answer": 1380000,
            "tolerance": 500,
            "unit": "$",
            "explain": "Total budget = Base Estimate x (1 + Contingency %) = 1,200,000 x 1.15 = $1,380,000.",
        },
        "es": {
            "q": "Un estimado de costo base es $1,200,000. La gerencia aplica una contingencia del 15%. Calcula el presupuesto total incluyendo la contingencia.",
            "answer": 1380000,
            "tolerance": 500,
            "unit": "$",
            "explain": "Presupuesto total = Estimado Base x (1 + % Contingencia) = 1,200,000 x 1.15 = $1,380,000.",
        },
    },
    {
        "id": "num12",
        "type": "numeric",
        "topic": "Progress and Performance Measurement",
        "en": {
            "q": "Planned productivity is 10 units/day; actual productivity is 8 units/day. Calculate the Productivity Factor (Actual / Planned). Round to 2 decimals.",
            "answer": 0.80,
            "tolerance": 0.01,
            "unit": "",
            "explain": "Productivity Factor = Actual / Planned = 8 / 10 = 0.80 (80% of planned productivity — an unfavorable trend).",
        },
        "es": {
            "q": "La productividad planificada es 10 unidades/día; la productividad real es 8 unidades/día. Calcula el Factor de Productividad (Real / Planificado). Redondea a 2 decimales.",
            "answer": 0.80,
            "tolerance": 0.01,
            "unit": "",
            "explain": "Factor de Productividad = Real / Planificado = 8 / 10 = 0.80 (80% de la productividad planificada — tendencia desfavorable).",
        },
    },
    {
        "id": "num13",
        "type": "numeric",
        "topic": "Schedule Planning and Development",
        "en": {
            "q": "An activity has a Late Finish (LF) of day 25 and an Early Finish (EF) of day 18. Calculate the Total Float (TF = LF - EF) in days.",
            "answer": 7,
            "tolerance": 0,
            "unit": " days",
            "explain": "Total Float = LF - EF = 25 - 18 = 7 days. This is the amount of time the activity can slip without delaying the project finish date.",
        },
        "es": {
            "q": "Una actividad tiene un Fin Tardío (LF) en el día 25 y un Fin Temprano (EF) en el día 18. Calcula la Holgura Total (TF = LF - EF) en días.",
            "answer": 7,
            "tolerance": 0,
            "unit": " días",
            "explain": "Holgura Total = LF - EF = 25 - 18 = 7 días. Es el tiempo que la actividad puede atrasarse sin retrasar la fecha de fin del proyecto.",
        },
    },
    {
        "id": "num14",
        "type": "numeric",
        "topic": "EVM",
        "en": {
            "q": "A project has BCWS = $200,000, BCWP = $180,000, and ACWP = $210,000. Calculate the Cost Variance (CV = BCWP - ACWP).",
            "answer": -30000,
            "tolerance": 1,
            "unit": "$",
            "explain": "CV = BCWP - ACWP = 180,000 - 210,000 = -$30,000 (cost overrun; unfavorable).",
        },
        "es": {
            "q": "Un proyecto tiene BCWS = $200,000, BCWP = $180,000 y ACWP = $210,000. Calcula la Variación de Costo (CV = BCWP - ACWP).",
            "answer": -30000,
            "tolerance": 1,
            "unit": "$",
            "explain": "CV = BCWP - ACWP = 180,000 - 210,000 = -$30,000 (sobrecosto; desfavorable).",
        },
    },
]

TOPICS = sorted(set(q["topic"] for q in QUESTIONS))
TYPE_LABELS = {
    "mcq": "Multiple Choice / Opción Múltiple",
    "fill": "Fill in the Blank / Completar",
    "sequence": "Sequencing / Secuenciamiento",
    "numeric": "Numeric Problem / Problema Numérico",
}

# ----------------------------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------------------------
defaults = {
    "quiz_active": False,
    "queue": [],
    "current_idx": 0,
    "score": 0,
    "answered": False,
    "last_correct": None,
    "seq_order": {},
    "history": [],
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


def start_quiz(selected_topics, selected_types, n_questions):
    pool = [q for q in QUESTIONS if q["topic"] in selected_topics and q["type"] in selected_types]
    random.shuffle(pool)
    st.session_state.queue = pool[:n_questions]
    st.session_state.current_idx = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.last_correct = None
    st.session_state.quiz_active = True
    st.session_state.seq_order = {}
    st.session_state.history = []


def reset_quiz():
    st.session_state.quiz_active = False
    st.session_state.queue = []
    st.session_state.current_idx = 0


# ----------------------------------------------------------------------------
# SIDEBAR — SETUP
# ----------------------------------------------------------------------------
st.sidebar.title("📐 CCP Exam Prep")
st.sidebar.caption("AACE Total Cost Management Framework")

if not st.session_state.quiz_active:
    st.sidebar.subheader("Setup / Configuración")
    sel_topics = st.sidebar.multiselect("Topics / Temas", TOPICS, default=TOPICS)
    sel_types = st.sidebar.multiselect(
        "Question types / Tipos de pregunta",
        list(TYPE_LABELS.keys()),
        default=list(TYPE_LABELS.keys()),
        format_func=lambda t: TYPE_LABELS[t],
    )
    max_available = len([q for q in QUESTIONS if q["topic"] in sel_topics and q["type"] in sel_types])
    n_q = st.sidebar.slider("Number of questions / Número de preguntas", 1, max(max_available, 1), min(10, max(max_available, 1)))

    if st.sidebar.button("▶ Start Quiz / Iniciar", type="primary", use_container_width=True):
        if not sel_topics or not sel_types:
            st.sidebar.error("Select at least one topic and one type. / Selecciona al menos un tema y un tipo.")
        else:
            start_quiz(sel_topics, sel_types, n_q)
            st.rerun()
else:
    st.sidebar.metric("Score / Puntaje", f"{st.session_state.score} / {len(st.session_state.queue)}")
    st.sidebar.progress((st.session_state.current_idx) / max(len(st.session_state.queue), 1))
    if st.sidebar.button("⏹ End Quiz / Terminar", use_container_width=True):
        reset_quiz()
        st.rerun()

# ----------------------------------------------------------------------------
# MAIN AREA
# ----------------------------------------------------------------------------
st.title("CCP Exam Prep")
st.caption("Certified Cost Professional (AACE International) — Practice Questions | Preguntas de Práctica")

if not st.session_state.quiz_active:
    st.info(
        "👈 Configure your quiz in the sidebar and click **Start Quiz**.\n\n"
        "👈 Configura tu examen de práctica en la barra lateral y haz clic en **Iniciar**."
    )
    st.markdown("### Question bank overview / Resumen del banco de preguntas")
    counts = {}
    for q in QUESTIONS:
        counts.setdefault(q["type"], 0)
        counts[q["type"]] += 1
    cols = st.columns(len(TYPE_LABELS))
    for col, (t, label) in zip(cols, TYPE_LABELS.items()):
        col.metric(label.split(" / ")[0], counts.get(t, 0))

elif st.session_state.current_idx >= len(st.session_state.queue):
    # Quiz finished
    total = len(st.session_state.queue)
    score = st.session_state.score
    pct = (score / total * 100) if total else 0
    st.success(f"✅ Quiz complete! / ¡Examen completo!  —  {score}/{total} ({pct:.0f}%)")

    if pct >= 80:
        st.balloons()
        st.markdown("**Excellent work — exam ready territory.** / **Excelente trabajo, nivel listo para el examen.**")
    elif pct >= 60:
        st.markdown("**Solid effort — review the missed topics below.** / **Buen esfuerzo, repasa los temas fallados abajo.**")
    else:
        st.markdown("**Keep studying the TCM Framework chapters below.** / **Sigue estudiando los capítulos del Marco TCM.**")

    st.markdown("---")
    st.subheader("Review / Repaso")
    for h in st.session_state.history:
        icon = "✅" if h["correct"] else "❌"
        with st.expander(f"{icon} [{h['topic']}] {h['q_en']}"):
            st.markdown(f"**EN:** {h['explain_en']}")
            st.markdown(f"**ES:** {h['explain_es']}")

    if st.button("🔁 New Quiz / Nuevo Examen", type="primary"):
        reset_quiz()
        st.rerun()

else:
    q = st.session_state.queue[st.session_state.current_idx]
    en, es = q["en"], q["es"]

    st.caption(f"Question {st.session_state.current_idx + 1} of {len(st.session_state.queue)}  |  Topic: {q['topic']}  |  {TYPE_LABELS[q['type']]}")
    st.markdown(f"### {en['q']}")
    st.markdown(f"*{es['q']}*")
    st.markdown("---")

    user_answer = None

    # ---- MCQ ----
    if q["type"] == "mcq":
        options_display = [f"{en['options'][i]}  /  {es['options'][i]}" for i in range(len(en["options"]))]
        choice = st.radio("Select one / Selecciona una", options_display, index=None, key=f"mcq_{q['id']}")
        if choice is not None:
            user_answer = options_display.index(choice)

    # ---- FILL IN THE BLANK ----
    elif q["type"] == "fill":
        text = st.text_input("Your answer / Tu respuesta", key=f"fill_{q['id']}")
        user_answer = text.strip().lower() if text else None

    # ---- SEQUENCING ----
    elif q["type"] == "sequence":
        st.write("Assign the correct order (1 = first) to each item: / Asigna el orden correcto (1 = primero) a cada elemento:")
        items = en["items"]
        items_es = es["items"]
        n = len(items)
        order_map = {}
        for i, (item_en, item_es) in enumerate(zip(items, items_es)):
            val = st.number_input(
                f"{item_en}  /  {item_es}",
                min_value=0, max_value=n, step=1, value=0,
                key=f"seq_{q['id']}_{i}",
            )
            order_map[item_en] = val
        if all(v != 0 for v in order_map.values()) and len(set(order_map.values())) == n:
            ordered = sorted(order_map.keys(), key=lambda k: order_map[k])
            user_answer = ordered

    # ---- NUMERIC ----
    elif q["type"] == "numeric":
        num = st.number_input("Your answer / Tu respuesta", key=f"num_{q['id']}", format="%.4f", step=0.01)
        user_answer = num

    st.markdown("")
    submit_disabled = user_answer is None or (q["type"] == "fill" and user_answer == "")
    if not st.session_state.answered:
        if st.button("Submit / Enviar", type="primary", disabled=submit_disabled):
            correct = False
            if q["type"] == "mcq":
                correct = user_answer == en["answer"]
            elif q["type"] == "fill":
                correct = user_answer in [a.lower() for a in en["answers"]]
            elif q["type"] == "sequence":
                correct = user_answer == en["correct_order"]
            elif q["type"] == "numeric":
                correct = abs(user_answer - en["answer"]) <= en["tolerance"]

            st.session_state.answered = True
            st.session_state.last_correct = correct
            if correct:
                st.session_state.score += 1
            st.session_state.history.append({
                "topic": q["topic"],
                "q_en": en["q"],
                "correct": correct,
                "explain_en": en["explain"],
                "explain_es": es["explain"],
            })
            st.rerun()
    else:
        if st.session_state.last_correct:
            st.success("✅ Correct! / ¡Correcto!")
        else:
            st.error("❌ Not quite. / No es correcto.")
            if q["type"] == "mcq":
                st.write(f"**Correct answer / Respuesta correcta:** {en['options'][en['answer']]} / {es['options'][en['answer']]}")
            elif q["type"] == "fill":
                st.write(f"**Correct answer / Respuesta correcta:** {en['answers'][0]}")
            elif q["type"] == "sequence":
                st.write(f"**Correct order / Orden correcto:** {' → '.join(en['correct_order'])}")
            elif q["type"] == "numeric":
                st.write(f"**Correct answer / Respuesta correcta:** {en['unit']}{en['answer']}")

        with st.expander("💡 Explanation / Explicación", expanded=True):
            st.markdown(f"**EN:** {en['explain']}")
            st.markdown(f"**ES:** {es['explain']}")

        if st.button("Next ➡ / Siguiente ➡", type="primary"):
            st.session_state.current_idx += 1
            st.session_state.answered = False
            st.session_state.last_correct = None
            st.rerun()
