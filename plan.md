Plan de trabajo — Plataforma Inteligente de Segmentación de Clientes

Problema y objetivo
Se requiere una solución de segmentación de clientes bancarios basada en reglas (Platinum/Gold/Silver), con panel de control, exportaciones, y un agente de IA “Code Quality Checker” conectado a la API de Groq. La interfaz principal debe ser web tradicional (no Streamlit/Gradio). Los datos deben residir en un SGBD (sin entrada JSON).

Supuestos acordados
- Stack: React (frontend) + FastAPI (backend) + PostgreSQL (DB).
- Integración Groq: servicio dedicado para el agente de calidad de código.
- Entregables en español.

Arquitectura propuesta (alto nivel)
- Frontend web (React): Login, Motor de reglas (Admin), Panel de control y Exportación (Gerente).
- Backend (FastAPI):
  - Autenticación y roles (Administrador/Gerente).
  - Motor de reglas y motor de segmentación automática.
  - API de dashboard con filtros y totales.
  - Exportación CSV/PDF.
  - Servicio de IA (cliente Groq) para el “Code Quality Checker”.
- Base de datos (PostgreSQL): clientes, cuentas, transacciones, reglas, asignaciones de segmento, usuarios, auditoría y exportaciones.
- Agente de IA (Streamlit o Gradio): UI aislada para revisión de calidad de código con Groq.

Entregables (artefactos)
1) Documento de requisitos funcionales (FRD)
2) Documento de Arquitectura y Arquitectura de Aplicaciones
3) Diseño de BD: modelo lógico, físico y diagrama ER
4) Diseño UI/UX/Wireframe
5) Código de software y aplicación funcional
6) Scripts de prueba funcional (CSV/Excel)
7) Matriz de trazabilidad (CSV/Excel)
8) Manual de usuario final (pantallas + guía)
9) Agente IA “Code Quality Checker” con Groq

Estructura de proyecto propuesta
- /frontend (React)
- /backend (FastAPI)
- /ai-agent (Streamlit o Gradio)
- /docs (FRD, arquitectura, BD, UX, manual)
- /tests (casos CSV/Excel y trazabilidad)

Fases y actividades
1) Descubrimiento y diseño
   - Redactar FRD y alcance detallado por rol.
   - Definir arquitectura (capas, integraciones, seguridad).
   - Diseñar modelo lógico y físico (ER + diccionario de datos).
   - Wireframes y flujo UX.
2) Implementación backend
   - Autenticación y roles.
   - CRUD de reglas y motor de segmentación.
   - Endpoints de dashboard con filtros y totales.
   - Exportación CSV y PDF.
   - Cliente Groq + servicio IA (key vía .env).
3) Implementación frontend
   - Login, motor de reglas (Admin).
   - Panel y exportación (Gerente).
   - Tablas con filtros, totales, y perfiles.
4) Agente IA “Code Quality Checker”
   - App Streamlit/Gradio separada.
   - Entrada: código + checklist.
   - Salida: observaciones por ítem + sugerencias.
5) Documentación y pruebas
   - FRD, arquitectura, BD (lógico/físico/ER), UX.
   - Manual de usuario final.
   - Casos de prueba en CSV/Excel.
   - Matriz de trazabilidad en CSV/Excel.

Notas clave
- No usar Streamlit/Gradio para la UI principal.
- Datos en SGBD; evitar carga directa JSON.
- Integración Groq como servicio dedicado y aislado.
