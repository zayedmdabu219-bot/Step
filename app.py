import os
import threading
import time
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
DEFAULT_CHAT_ID = int(os.environ.get("DEFAULT_CHAT_ID", "6875148209"))
DEFAULT_DELAY = 600  # ১০ মিনিট = ৬০০ সেকেন্ড


def delete_worker(chat_id: int, message_id: int | None, delay: int):
    time.sleep(delay)
    if not BOT_TOKEN or not message_id:
        return
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/deleteMessage"
    try:
        requests.post(
            url,
            json={"chat_id": chat_id, "message_id": message_id},
            timeout=10,
        )
    except Exception:
        pass


@app.route("/delete-after-10m", methods=["POST"])
@app.route("/delete-after-10s", methods=["POST"])
def delete_after_delay():
    data = request.get_json(silent=True) or request.form.to_dict() or {}
    chat_id = int(data.get("chat_id") or DEFAULT_CHAT_ID)
    message_id = data.get("message_id")
    delay = int(data.get("delay") or DEFAULT_DELAY)

    if message_id is not None:
        message_id = int(message_id)

    t = threading.Thread(
        target=delete_worker,
        args=(chat_id, message_id, delay),
        daemon=True,
    )
    t.start()

    return jsonify({"status": "scheduled", "chat_id": chat_id, "delay": delay}), 200


@app.route("/", methods=["GET"])
def home():
    return "Auto-delete worker is running", 200


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
  
