"""Streamlit interface for the AI video generator."""

import os
import re
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env.local")
load_dotenv(BASE_DIR / ".env")

from video_generator import AIVideoGenerator, SUPPORTED_LANGUAGES  # noqa: E402

OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

st.set_page_config(page_title="AI Video Studio", page_icon="🎬", layout="centered")
st.title("🎬 AI Video Studio")
st.caption("Bir konu yaz; yapay zekâ sahneleri, görselleri ve seslendirmeyi hazırlasın.")
st.info("Görsel üretimi OpenAI API kullanır. API kullanımı ücretlidir ve hesabında yeterli kredi bulunmalıdır.")

with st.form("video-form"):
    prompt = st.text_area(
        "Video konusu",
        placeholder="Örn. Uzay araştırmalarının insanlığa katkılarını anlatan kısa bir video",
        height=130,
    )
    left, right = st.columns(2)
    with left:
        scene_count = st.slider("Sahne sayısı", min_value=1, max_value=8, value=4)
        language = st.selectbox(
            "Seslendirme dili",
            options=list(SUPPORTED_LANGUAGES),
            format_func=lambda code: SUPPORTED_LANGUAGES[code],
        )
    with right:
        filename = st.text_input("Çıktı adı", value="video.mp4")
        subtitles = st.checkbox("Altyazı ekle", value=False)
    character = st.text_input("Sabit karakter (isteğe bağlı)")
    submitted = st.form_submit_button("Videoyu oluştur", type="primary", use_container_width=True)

if submitted:
    if not prompt.strip():
        st.error("Önce videonun konusunu yaz.")
        st.stop()
    if not os.getenv("OPENAI_API_KEY"):
        st.error("OPENAI_API_KEY bulunamadı. Yerelde .env.local dosyası oluşturup anahtarı içine ekle.")
        st.stop()

    output_name = Path(filename).name
    if not output_name.lower().endswith(".mp4"):
        output_name += ".mp4"
    output_name = re.sub(r"[^A-Za-z0-9._-]", "_", output_name)

    generator = AIVideoGenerator(output_dir=str(OUTPUT_DIR))
    try:
        with st.spinner("Sahneler ve ses hazırlanıyor, video birleştiriliyor…"):
            video_path = generator.create_video(
                prompt=prompt.strip(),
                scene_count=scene_count,
                output_name=output_name,
                language=language,
                character_desc=character.strip() or None,
                add_subtitles=subtitles,
            )
        st.success("Video hazır.")
        video_bytes = Path(video_path).read_bytes()
        st.video(video_bytes)
        st.download_button(
            "MP4 videoyu indir",
            data=video_bytes,
            file_name=output_name,
            mime="video/mp4",
            use_container_width=True,
        )
    except Exception as exc:
        st.error(f"Video oluşturulamadı: {exc}")
        st.caption("OpenAI hesabında API kredisi bulunduğunu ve ağ bağlantısını kontrol et.")
