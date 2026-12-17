# Sowndaryagowri N portfolio
## Run on your computer (Python 3.11)
    python -m venv .venv
    .venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
    pip install -r backend/requirements.txt
    uvicorn backend.main:app --reload
Open http://localhost:8000. The first start downloads the embedding model.

## Hosting (works with your computer off)
Hugging Face Docker Space, 2 vCPU / 16 GB. Creating one needs the PRO plan (about $9/month).
Create a Space (Docker), upload this folder, and add this at the top of the Space's README.md:

    ---
    sdk: docker
    app_port: 7860
    ---
Limits: free-hardware Spaces sleep when idle, so the first visit can be slow; local disk is temporary.
Render's free 512 MB tier is likely too small for Sentence Transformers.
A public Space shows all its files, including the resume.

## Demo videos and GitHub Pages
Demos are YouTube embeds, set in knowledge/content.json. After editing, run: python build_pages.py
Publish with Settings > Pages > Deploy from a branch > main, /docs.
YouTube players need the page served from a web address; opened as a local file they show error 153.
To test locally: python -m http.server 8000 --directory docs
