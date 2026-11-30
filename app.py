"""
Plant Doctor: offline leaf disease detection app (English / Hindi / Marathi).

Run:   streamlit run app.py
It opens in your browser at http://localhost:8501 and works without internet.
"""
from html import escape

import streamlit as st
from PIL import Image

from disease_info import LANGS, UI, get_info
from plant_doctor_core import PlantDoctor

LOW_CONFIDENCE = 0.60  # below this we ask for a better photo

st.set_page_config(page_title="Plant Doctor", page_icon="🌿", layout="centered")

# ---------------------------------------------------------------- look & feel (no internet needed)
st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.block-container {padding-top: 1.2rem; max-width: 780px;}
html, body, [class*="css"] {font-family: "Segoe UI", "Nirmala UI", "Noto Sans", system-ui, sans-serif;}

.hero {position: relative; overflow: hidden; border-radius: 26px; padding: 30px 30px 26px;
  background: radial-gradient(circle at 85% 15%, #74C69D 0%, transparent 38%),
              linear-gradient(135deg, #081C15 0%, #1B4332 55%, #2D6A4F 100%);
  color: #fff; box-shadow: 0 14px 34px rgba(27, 67, 50, .30);}
.hero .leaf {position: absolute; right: -18px; bottom: -40px; font-size: 170px; opacity: .16; transform: rotate(-18deg);}
.hero .kicker {font-size: 12px; letter-spacing: 3px; text-transform: uppercase; color: #B7E4C7; font-weight: 700;}
.hero h1 {font-size: 44px; line-height: 1.05; margin: 6px 0 8px; color: #fff; font-weight: 800;}
.hero h1 span {color: #95D5B2;}
.hero p {color: #D8F3DC; font-size: 16px; margin: 0 0 16px; max-width: 520px;}
.chip {display: inline-block; padding: 6px 14px; margin: 0 8px 6px 0; border-radius: 999px; font-size: 13px;
  font-weight: 600; background: rgba(255, 255, 255, .12); border: 1px solid rgba(255, 255, 255, .25); color: #fff;}

.section {font-size: 14px; font-weight: 800; letter-spacing: .5px; text-transform: uppercase; color: #2D6A4F; margin: 22px 0 6px;}

.result {border-radius: 24px; padding: 24px; margin-top: 6px; display: flex; gap: 22px; align-items: center;
  box-shadow: 0 10px 26px rgba(0, 0, 0, .08);}
.result.sick {background: linear-gradient(135deg, #FFF1EC, #FFE3D8); border: 1px solid #F6B8A4;}
.result.ok {background: linear-gradient(135deg, #EAF7EE, #D2F0DC); border: 1px solid #95D5B2;}
.ring {flex: 0 0 118px; height: 118px; border-radius: 50%; display: grid; place-items: center;}
.ring div {width: 90px; height: 90px; border-radius: 50%; background: #fff; display: grid; place-items: center; text-align: center;}
.ring b {font-size: 24px; color: #1B2A22; line-height: 1;}
.ring small {display: block; font-size: 10px; color: #5C6B63; text-transform: uppercase; letter-spacing: 1px; margin-top: 3px;}
.status {font-size: 14px; font-weight: 800; letter-spacing: .5px; text-transform: uppercase;}
.sick .status {color: #C8553D;}
.ok .status {color: #2D6A4F;}
.disease {font-size: 30px; font-weight: 800; color: #1B2A22; line-height: 1.15; margin: 4px 0 10px;}
.tag {display: inline-block; padding: 5px 12px; margin: 0 6px 6px 0; border-radius: 999px; font-size: 13px;
  background: #fff; border: 1px solid rgba(0, 0, 0, .08); color: #1B2A22;}
.tag b {color: #2D6A4F;}

.warn {margin-top: 12px; padding: 12px 16px; border-radius: 14px; background: #FFF8E6; border: 1px dashed #E9B949;
  color: #7A5A00; font-size: 14px;}
.symptom {margin-top: 8px; padding: 16px 18px; border-radius: 18px; background: #fff; border: 1px solid #D8F3DC;
  font-size: 15px; color: #1B2A22;}
.step {display: flex; gap: 14px; align-items: flex-start; padding: 14px 16px; margin-bottom: 10px;
  border-radius: 18px; background: #fff; border: 1px solid #D8F3DC; box-shadow: 0 3px 10px rgba(27, 67, 50, .05);}
.step .n {flex: 0 0 34px; height: 34px; border-radius: 50%; display: grid; place-items: center;
  background: #2D6A4F; color: #fff; font-weight: 800;}
.step .t {font-size: 15px; color: #1B2A22; padding-top: 6px;}
.note {font-size: 13px; color: #5C6B63; margin-top: 4px;}
.alt {display: flex; justify-content: space-between; padding: 8px 2px; border-bottom: 1px solid #E3F2E9; font-size: 14px;}
.speed {text-align: center; margin-top: 16px; font-size: 13px; color: #2D6A4F; font-weight: 600;}
.foot {text-align: center; color: #5C6B63; font-size: 12px; margin-top: 28px;}

div[role="radiogroup"] {gap: 6px; flex-wrap: wrap;}
div[role="radiogroup"] label {background: #fff; border: 1px solid #B7E4C7; border-radius: 999px; padding: 4px 14px 4px 8px;}
[data-testid="stFileUploader"] section {border: 2px dashed #74C69D; border-radius: 20px; background: #fff;}
[data-testid="stImage"] img {border-radius: 20px; box-shadow: 0 10px 24px rgba(0, 0, 0, .12);}
</style>
""", unsafe_allow_html=True)


def html(s):
    st.markdown(s, unsafe_allow_html=True)


# ---------------------------------------------------------------- language
lang_name = st.radio("🌐 Language / भाषा", list(LANGS.values()), horizontal=True)
lang = next(code for code, name in LANGS.items() if name == lang_name)
T = UI[lang]

title = escape(T["title"].replace("🌿", "").strip())
first, _, rest = title.partition(" ")
html(
    '<div class="hero"><div class="leaf">🍃</div>'
    '<div class="kicker">AI · Leaf Health Scanner</div>'
    f'<h1>{first} <span>{rest}</span></h1>'
    f'<p>{escape(T["subtitle"])}</p>'
    '<span class="chip">📴 100% Offline</span>'
    '<span class="chip">🗣️ English · हिन्दी · मराठी</span>'
    '<span class="chip">🌱 4 crops · 15 diseases</span>'
    '<span class="chip">⚡ MobileNetV2 CNN</span>'
    '</div>'
)


# ---------------------------------------------------------------- model (loaded once)
@st.cache_resource
def load_model():
    return PlantDoctor()


try:
    doctor = load_model()
except (FileNotFoundError, ValueError) as err:
    st.error(T["no_model"])
    st.code(str(err))
    st.stop()

# ---------------------------------------------------------------- input photo
html(f'<div class="section">📸 {escape(T["choose_source"])}</div>')
source = st.radio(T["choose_source"], [T["upload"], T["camera"]], horizontal=True, label_visibility="collapsed")
st.caption("💡 " + T["tip"])
if source == T["upload"]:
    photo = st.file_uploader(T["upload"], type=["jpg", "jpeg", "png"], label_visibility="collapsed")
else:
    photo = st.camera_input(T["camera"], label_visibility="collapsed")

# ---------------------------------------------------------------- result
if photo is not None:
    image = Image.open(photo).convert("RGB")
    left, right = st.columns([1, 1.25], gap="medium")
    with left:
        try:
            st.image(image, width="stretch")          # newest Streamlit
        except Exception:
            st.image(image, use_container_width=True)

    with st.spinner("🔬 ..."):
        results, elapsed_ms = doctor.predict(image, top_k=3)
    best = results[0]
    info = get_info(best["label"])
    conf = best["confidence"]
    pct = conf * 100
    healthy = info["healthy"]
    ring_color = "#40916C" if healthy else "#E76F51"
    status = ("✅ " + T["healthy_msg"]) if healthy else ("⚠️ " + T["disease_msg"])

    with right:
        html(f'<div class="section">🩺 {escape(T["result"])}</div>')
        html(
            f'<div class="result {"ok" if healthy else "sick"}">'
            f'<div class="ring" style="background: conic-gradient({ring_color} {pct:.1f}%, #E9ECEA 0);">'
            f'<div><span><b>{pct:.0f}%</b><small>{escape(T["confidence"])}</small></span></div></div>'
            '<div>'
            f'<div class="status">{escape(status)}</div>'
            f'<div class="disease">{escape(info["name"][lang])}</div>'
            f'<span class="tag">🌾 <b>{escape(T["crop"])}:</b> {escape(info["crop"][lang])}</span>'
            f'<span class="tag">🦠 <b>{escape(T["cause"])}:</b> {escape(info["cause"][lang])}</span>'
            '</div></div>'
        )
        if conf < LOW_CONFIDENCE:
            html(f'<div class="warn">🤔 {escape(T["low_conf"])}</div>')

    html(f'<div class="section">🔍 {escape(T["symptoms"])}</div>')
    html(f'<div class="symptom">{escape(info["symptoms"][lang])}</div>')

    html(f'<div class="section">💊 {escape(T["remedy"])}</div>')
    html("".join(f'<div class="step"><div class="n">{i}</div><div class="t">{escape(s)}</div></div>'
                 for i, s in enumerate(info["remedy"][lang], start=1)))
    html(f'<div class="note">ℹ️ {escape(info["note"][lang])}</div>')

    with st.expander("📊 " + T["others"]):
        rows = ""
        for r in results[1:]:
            o = get_info(r["label"])
            rows += (f'<div class="alt"><span>{escape(o["crop"][lang])} – {escape(o["name"][lang])}</span>'
                     f'<b>{r["confidence"] * 100:.1f}%</b></div>')
        html(rows)

    html(f'<div class="speed">⚡ {escape(T["time"].format(ms=int(elapsed_ms)))}</div>')

html(f'<div class="foot">{escape(T["footer"])}</div>')
