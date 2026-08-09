# FindAThread — Virtual Outfit Planner

[![CI](https://github.com/Romatomato1/FindAThread/actions/workflows/ci.yml/badge.svg)](https://github.com/Romatomato1/FindAThread/actions/workflows/ci.yml)

A capstone project (CSS 497, University of Washington) that solves outfit-decision fatigue:
upload photos of your clothes, let Google's Vision API automatically categorize and describe
them, then mix and match pieces from your virtual wardrobe to build and save outfits.

Built by **Roman Gofman** and **Sanket Karna**.

## Screenshots

| Login | Signup |
|---|---|
| ![Login screen](screenshots/login.png) | ![Signup screen](screenshots/signup.png) |

| Upload & manage outfits | Manage wardrobes |
|---|---|
| ![Upload a clothing item and manage outfits](screenshots/upload.png) | ![Wardrobe management](screenshots/wardrobe-management.png) |

**Wardrobe category grid** — items auto-categorized from uploaded photos, with hover details:

![Tops category, populated from uploaded images](screenshots/tops-category.png)

**Outfit builder** — pick a head, top, bottom, and shoes from your wardrobe to assemble and save an outfit:

![Outfit builder with four selectable slots](screenshots/outfit-builder.png)

*(Rendered from the actual templates with mock data, since the original Azure/Google Cloud
resources are no longer active — see [Running it locally](#running-it-locally).)*

## How it works

1. **Upload** a photo of a clothing item and pick a gender tag.
2. The image is stored in **Azure Blob Storage**, then sent to **Google Cloud Vision** for object
   and label detection plus dominant-color extraction.
3. Detected objects/labels are scored against curated keyword sets (head/top/bottom/shoe) using a
   **Jaccard similarity** match, and the dominant color is mapped to a human-readable name via
   [the Color API](https://www.thecolorapi.com/) plus a nearest-neighbor lookup against a fixed
   palette.
4. The resulting category, color, and generated description are stored in **Azure SQL** alongside
   the item's image URL, scoped to the user's current wardrobe.
5. In the outfit builder, items pulled from your wardrobe (grouped by category) can be selected
   for a head/top/bottom/shoes slot and saved as a named outfit.

## Architecture

Three-tier: a Flask + HTML/CSS/JS presentation layer, a Python application layer implementing the
categorization logic above, and an Azure SQL data layer (images live in Blob Storage; the DB
stores metadata and URLs).

![Three-tier architecture](screenshots/architecture-diagram.png)

![Database entity relationship diagram](screenshots/database-erd.png)

Every user's wardrobes, clothing items, and outfits are scoped by `UserID`/`WardrobeID` foreign
keys so each user only ever sees their own data.

## Tech stack

Python, Flask, Jinja2 · plain HTML/CSS/JavaScript (a small shared design system in
`static/css/app.css`, no framework) · Azure SQL Database · Azure Blob Storage · Google Cloud
Vision API · pyodbc · NLTK (Jaccard similarity tokenization)

## Running it locally

```bash
pip install -r requirements.txt
cp .env.example .env   # fill in your own Azure SQL / Blob / Google Vision credentials
python app.py
```

**Heads up:** the Azure SQL database, Azure Blob Storage container, and Google Cloud Vision
project this was originally built against were course resources and are no longer active. The
app will run, but any route that touches the database or blob storage (signup, login, upload,
wardrobe/outfit management) needs its own Azure SQL database (schema in the ERD above), Azure
Storage account, and Google Cloud Vision service account configured in `.env` to actually work
end-to-end.

## Tests

The categorization logic (color matching, Jaccard label scoring) and route rendering are unit
tested without needing a database or cloud credentials:

```bash
pip install -r requirements-dev.txt
pytest tests/
```

CI (`.github/workflows/ci.yml`) runs on every push: a syntax/import check, a static check that
every `render_template()` call points at a template that actually exists, and the test suite.

## Project report

The full capstone report — requirements, design rationale, testing results, and lessons learned —
is in [`Final Report 497.docx`](Final%20Report%20497.docx). A one-page summary is in
[`Poster.png`](Poster.png).

## Team & acknowledgments

Advisor: Professor A. Retik · Sponsors: Krishna Langille, Pavan Sai Ram Korumilli · Testers: Jacob
Tea Lee, Kobe Kamin

## Possible next steps

- AI-powered outfit recommendations instead of fully manual selection
- A native mobile app (currently works in a mobile browser only)
- A fit predictor to visualize an outfit on the user rather than just on a silhouette
