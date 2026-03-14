from flask import Flask, request, send_file, jsonify
import qrcode
import io

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "QR API en AKS",
        "endpoints": {
            "health": "/health",
            "generate": "/generate?text=Hola_AKS_QR_API_arz7"
        }
    })

@app.route("/health", methods=["GET"])
def health():
    return "ok", 200

@app.route("/generate", methods=["GET"])
def generate_qr():
    text = request.args.get("text")
    if not text:
        return jsonify({"error": "Debe enviar el parametro ?text="}), 400

    img = qrcode.make(text)
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return send_file(buf, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)