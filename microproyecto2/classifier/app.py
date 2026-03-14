from flask import Flask, request, jsonify
from gluoncv.model_zoo import get_model
from mxnet import nd
from mxnet.gluon.data.vision import transforms
from PIL import Image
import numpy as np
import io

app = Flask(__name__)

CLASS_NAMES = [
    "airplane", "automobile", "bird", "cat", "deer",
    "dog", "frog", "horse", "ship", "truck"
]

net = get_model("cifar_resnet20_v1", classes=10, pretrained=True)

transform_fn = transforms.Compose([
    transforms.Resize(32),
    transforms.CenterCrop(32),
    transforms.ToTensor(),
    transforms.Normalize([0.4914, 0.4822, 0.4465],
                         [0.2023, 0.1994, 0.2010])
])

@app.route("/health", methods=["GET"])
def health():
    return "ok", 200

@app.route("/predict", methods=["POST"])
def predict():
    if "img" not in request.files:
        return jsonify({"error": "Debe enviar un archivo en el campo 'img'"}), 400

    img = Image.open(io.BytesIO(request.files["img"].read())).convert("RGB")
    img_nd = transform_fn(nd.array(np.array(img)))

    pred = net(img_nd.expand_dims(axis=0))
    ind = int(nd.argmax(pred, axis=1).asscalar())
    prob = float(nd.softmax(pred)[0][ind].asscalar())

    return jsonify({
        "class": CLASS_NAMES[ind],
        "probability": round(prob, 4)
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
