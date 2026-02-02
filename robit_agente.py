# -*- coding: utf-8 -*-

from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__, static_folder='.')
CORS(app)

# =========================
# Página principal
# =========================
@app.route('/')
def index():
    return send_from_directory('.', 'robit.html')

# =========================
# Chat API
# =========================
@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json()
    mensaje = data.get('mensaje', '').lower().strip()

    # ---- SALUDO ----
    if any(p in mensaje for p in ['hola', 'buenas', 'hey', 'hello']):
        return jsonify({
            "respuesta": (
                "Hola 👋, soy Robit, el asistente publicitario de LT Consultores.\n\n"
                "Puedo ayudarte con información sobre productos, servicios, "
                "cursos de marketing o formas de contacto.\n\n"
                "Escribí *productos* y te los detallo."
            )
        })

    # ---- PRODUCTOS ----
    if 'producto' in mensaje:
        return jsonify({
            "respuesta": (
                "Nuestros productos incluyen:\n"
                "- Inventario bimestral de productos\n"
                "- Análisis de cartera de clientes\n"
                "- Volumen operativo\n"
                "- Análisis crediticio\n"
                "- Asesoría impositiva\n\n"
                "Escribí *servicios* y te los detallo."
            )
        })

    # ---- SERVICIOS ----
    if 'servicio' in mensaje:
        return jsonify({
            "respuesta": (
                "Nuestros servicios están pensados para mejorar tu negocio:\n"
                "- Diagnóstico comercial\n"
                "- Análisis de clientes y procesos\n"
                "- Estrategias personalizadas de ventas\n"
                "- Optimización operativa\n\n"
                "Escribí *cursos* y te los detallo."
            )
        })

    # ---- CURSOS ----
    if 'curso' in mensaje or 'marketing' in mensaje:
        return jsonify({
            "respuesta": (
                "Cursos de Marketing de Servicios:\n"
                "Aprendé a vender intangibles, mejorar tu propuesta de valor "
                "y potenciar tus ventas de forma profesional.\n\n"
                "Escribí *contacto* y te muestro cómo comunicarte."
            )
        })

    # ---- CONTACTO ----
    if 'contacto' in mensaje or 'email' in mensaje or 'whatsapp' in mensaje:
        return jsonify({
            "respuesta": "Podés contactarnos usando los botones de abajo 👇"
        })

    # ---- AGRADECIMIENTO ----
    if 'gracias' in mensaje:
        return jsonify({
            "respuesta": (
                "Gracias a vos 😊\n"
                "Cuando quieras, escribí *hola* y comenzamos."
            )
        })

    # ---- FALLBACK ----
    return jsonify({
        "respuesta": (
            "No llegué a entenderte 🤔\n"
            "Podés escribir: productos, servicios, cursos o contacto."
        )
    })

# =========================
# Ejecutar servidor
# =========================
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
