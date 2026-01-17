from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required
from .ai_engine import generate_reply

chat_bp = Blueprint("chat", __name__, url_prefix="/chat")


# ----------------------------
# CHAT PAGE
# ----------------------------
@chat_bp.route("/", methods=["GET"])
@login_required
def chat_page():
    return render_template("chat.html")


# ----------------------------
# SEND MESSAGE API
# ----------------------------
@chat_bp.route("/send", methods=["POST"])
@login_required
def send_message():
    data = request.get_json()
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"reply": "Please tell me how you're feeling."})

    reply = generate_reply(user_message)

    return jsonify({"reply": reply})
