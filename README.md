# AI Video Studio

A small Streamlit app that turns a topic into narrated scenes and an MP4 video.

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install packages with `python -m pip install -r requirements.txt`.
4. Copy `.env.example` to `.env.local` and set `OPENAI_API_KEY` locally.
5. Start the app with `streamlit run app.py`.

Generated videos and temporary media are stored in `outputs/`, which is ignored by Git.
OpenAI image generation requires API credits. Keep `.env.local` private and never commit it.
