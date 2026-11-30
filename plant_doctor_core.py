"""
Loads the trained TensorFlow Lite model and predicts the disease from a leaf photo.
Everything runs on this computer, so no internet is needed.
"""
import os
import time

import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(HERE, "model", "plant_disease_model.tflite")
LABELS_PATH = os.path.join(HERE, "model", "labels.txt")


def _make_interpreter(model_path):
    """Use whichever TFLite runtime is installed (smallest first)."""
    try:
        from ai_edge_litert.interpreter import Interpreter
    except ImportError:
        try:
            from tflite_runtime.interpreter import Interpreter
        except ImportError:
            import tensorflow as tf
            Interpreter = tf.lite.Interpreter
    return Interpreter(model_path=model_path)


class PlantDoctor:
    def __init__(self, model_path=MODEL_PATH, labels_path=LABELS_PATH):
        for path in (model_path, labels_path):
            if not os.path.exists(path):
                raise FileNotFoundError(f"Missing file: {path}")

        with open(labels_path, encoding="utf-8") as f:
            self.labels = [line.strip() for line in f if line.strip()]

        self.interpreter = _make_interpreter(model_path)
        self.interpreter.allocate_tensors()
        self.inp = self.interpreter.get_input_details()[0]
        self.out = self.interpreter.get_output_details()[0]
        _, self.height, self.width, _ = self.inp["shape"]

        n_out = int(self.out["shape"][-1])
        if n_out != len(self.labels):
            raise ValueError(f"Model has {n_out} outputs but labels.txt has {len(self.labels)} lines.")

    def preprocess(self, image):
        """Resize the photo to the model's size. Pixel scaling is done inside the model."""
        image = image.convert("RGB").resize((int(self.width), int(self.height)))
        x = np.asarray(image, dtype=np.float32)[None, ...]  # shape (1, 224, 224, 3), values 0-255
        if self.inp["dtype"] in (np.uint8, np.int8):  # only for fully-quantized models
            scale, zero = self.inp["quantization"]
            x = np.round(x / scale + zero).astype(self.inp["dtype"])
        return x

    def predict(self, image, top_k=3):
        x = self.preprocess(image)
        start = time.perf_counter()
        self.interpreter.set_tensor(self.inp["index"], x)
        self.interpreter.invoke()
        probs = self.interpreter.get_tensor(self.out["index"])[0].astype(np.float32)
        elapsed_ms = (time.perf_counter() - start) * 1000

        if self.out["dtype"] in (np.uint8, np.int8):
            scale, zero = self.out["quantization"]
            probs = (probs - zero) * scale
        if not np.isclose(probs.sum(), 1.0, atol=1e-2):  # safety: turn raw scores into probabilities
            e = np.exp(probs - probs.max())
            probs = e / e.sum()

        order = np.argsort(probs)[::-1][:top_k]
        results = [{"label": self.labels[i], "confidence": float(probs[i])} for i in order]
        return results, elapsed_ms

    def predict_file(self, path, top_k=3):
        with Image.open(path) as img:
            return self.predict(img, top_k)
