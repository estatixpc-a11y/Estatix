# Estatix weekly news carousel

Makes the Instagram carousel (1080×1350 PNGs) for the weekly Pune news article.

    cd tools/news-carousel
    npm i --no-save @fontsource/plus-jakarta-sans @fontsource/playfair-display
    python3 render.py week-YYYY-MM-DD.json out-YYYY-MM-DD   # needs google-chrome (or chromium) on PATH

The JSON follows week-2026-12-14.json: week, cover_title, cover_sub, 3–6 stories (tag, title, 2–3 points, who, todo), take_title, 3–4 take_points, sources, url.
Keep text short: story title ≤ 50 characters, each point ≤ 120, todo ≤ 130.
