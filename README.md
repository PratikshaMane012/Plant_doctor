# 🌿 Plant Doctor: AI-Based Plant Leaf Disease Detection

**EDI Project 1 · DESH · Vishwakarma Institute of Technology, Pune**

An offline AI app. Take or upload a photo of a leaf, and it tells you:
- the **crop** and the **disease** (or that the leaf is healthy)
- how **confident** the model is
- the **symptoms**, the **cause**, and **what to do** (remedy steps)

All of this is available in **English, हिन्दी and मराठी**, and works **without internet**.

| | |
|---|---|
| Crops | Corn (maize), bell pepper, potato, tomato |
| Classes | 19 (15 diseases + 4 healthy) |
| Dataset | PlantVillage |
| Model | MobileNetV2 CNN (transfer learning), compared with a baseline CNN |
| Offline model | TensorFlow Lite, float16 (about 5 MB) |
| App | Streamlit (runs on your laptop at `localhost`) |

---

## Step 1: Train the model on Google Colab (one time, ~40 min)

1. Go to <https://colab.research.google.com> → **Upload** → choose `train_model_colab.ipynb`.
2. **Runtime → Change runtime type → T4 GPU → Save.**
3. **Runtime → Run all.**
4. At the end, `plant_doctor_model.zip` downloads. It contains:
   - `plant_disease_model.tflite` (the offline model)
   - `labels.txt` (the class names)
   - `training_curves.png` and `confusion_matrix.png` (put these in your report/PPT)
5. Copy **`plant_disease_model.tflite`** and **`labels.txt`** into this project's `model/` folder.

The notebook prints test accuracy, precision, recall, F1-score, a baseline vs MobileNetV2 comparison, the model size and the time per image.

## Step 2: Run the app on your laptop

Needs Python 3.9–3.12. Install once (needs internet only this one time):

```bash
pip install -r requirements.txt
```

Then start the app (works offline from now on):

```bash
streamlit run app.py
```

It opens at `http://localhost:8501`. Pick a language, upload a leaf photo or take one with the webcam.

**Command-line version** (no browser):

```bash
python predict.py my_leaf.jpg --lang mr     # en / hi / mr
```

Test photos: download a few PlantVillage leaf images (Google "PlantVillage tomato early blight"), or photograph real leaves: one leaf, close up, in daylight, on a plain background.

---

## Project files

| File | What it does |
|---|---|
| `train_model_colab.ipynb` | Loads data, augments it, trains baseline CNN + MobileNetV2, evaluates, exports TFLite |
| `app.py` | The offline web app (design, language switch, results, remedies) |
| `plant_doctor_core.py` | Loads the `.tflite` model and makes predictions |
| `disease_info.py` | Disease names, causes, symptoms and remedies in 3 languages |
| `predict.py` | Command-line prediction |
| `model/` | Put `plant_disease_model.tflite` and `labels.txt` here |

## How it works (for the viva)

1. **Image acquisition:** PlantVillage images (training) / phone photo (app).
2. **Preprocessing:** resize to 224×224; augmentation with flips, rotations, brightness and contrast.
3. **CNN model:** MobileNetV2 pre-trained on ImageNet; we replace its last layer with our 19-class softmax layer.
4. **Training:** stage 1 trains only the new layer (Adam, lr 0.001); stage 2 fine-tunes the last 30 layers (lr 0.00001); early stopping prevents overfitting.
5. **Evaluation:** accuracy, precision, recall, F1-score, confusion matrix on a 10% test set the model never saw.
6. **Deployment:** converted to TensorFlow Lite (float16), so it is small and fast enough to run offline on a laptop, and later a phone.

## Limitations (be honest if asked)

- PlantVillage photos are taken in a lab on plain backgrounds, so accuracy on real field photos will be lower. Testing with our own field photos is the next step.
- It only knows the 19 classes it was trained on. A leaf from another crop will still be forced into one of them, which is why the app warns when confidence is below 60%.
- Remedies are general guidance. Doses must follow the product label or a local agriculture officer / KVK.
