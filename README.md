# EtsySOP

A workflow toolkit for listing fine art photography prints on Etsy via Printify. It combines an AI listing generator (Claude skill) with a zero-dependency Python CLI that uploads artwork, creates products, and publishes to your Etsy shop.

Built for a print-on-demand photography shop: portrait, landscape, and square poster formats, with SEO-optimized copy, fixed retail pricing, free economy shipping, and draft-first publishing.

## What This Project Does

```
Artwork (Final.jpg)
       │
       ▼
┌──────────────────────────┐
│  etsy-print-listing      │  ← Claude skill: title, description, 13 tags, pricing
│  (.claude/skills/…)      │
└────────────┬─────────────┘
             │ listing.json
             ▼
┌──────────────────────────┐
│  printify_tool.py        │  ← Upload image → Create product → Publish to Etsy
│  (printify/)             │
└────────────┬─────────────┘
             │
             ▼
      Etsy (Draft by default)
```

1. **Generate listing content** — The `etsy-print-listing` skill analyzes your photo and produces Etsy-ready title, description, tags, style/room picks, and tiered pricing.
2. **Publish via Printify** — `printify_tool.py` uploads the image, maps sizes to Printify variants, enables free economy shipping, and pushes the listing to Etsy.
3. **Review in Etsy Drafts** — By default, listings publish as **drafts** (Hide in Store). Add mockups, set Style/Room attributes, then go live manually.

## Project Structure

```
EtsySOP/
├── README.md                          ← You are here
├── .claude/
│   └── skills/etsy-print-listing/
│       └── SKILL.md                   ← Listing copy & pricing rules for Claude
├── printify/
│   ├── printify_tool.py               ← Printify API CLI
│   ├── README.md                      ← Detailed tool docs (中文)
│   ├── config.example.json            ← Shop & variant ID template
│   ├── listing.example.json           ← Listing JSON template
│   ├── config.json                    ← Local config (gitignored)
│   └── .env                           ← API token (gitignored)
├── listing_fuji.html                  ← Sample listing preview pages
└── listing_moss.html
```

## Quick Start

### Prerequisites

- macOS with Python 3 (stdlib only — no pip install required)
- A [Printify](https://printify.com) account connected to your Etsy shop
- A Printify Personal Access Token

### 1. Clone and configure

```bash
git clone https://github.com/SleepyTT/EtsySOP.git
cd EtsySOP/printify

cp config.example.json config.json
echo 'PRINTIFY_API_TOKEN=your_token_here' > .env
```

Generate a token at **Printify → My profile → Connections → Personal Access Token**.

Fill in `config.json` with your shop and variant IDs:

```bash
python3 printify_tool.py shops
python3 printify_tool.py blueprints poster
python3 printify_tool.py providers <blueprint_id>
python3 printify_tool.py variants <blueprint_id> <provider_id>
```

See [`printify/README.md`](printify/README.md) for the full setup guide.

### 2. Create a listing JSON

Use the `etsy-print-listing` Claude skill, or copy `listing.example.json`:

```json
{
  "title": "…",
  "description": "…",
  "tags": ["…"],
  "format": "square",
  "image": "/path/to/Final.jpg",
  "prices": { "8x8": 25.99, "11x11": 33.99, … }
}
```

Supported formats: `portrait`, `landscape`, `square`.

### 3. Publish

```bash
# Create Printify draft only
python3 printify_tool.py create my_listing.json

# Create and push to Etsy as draft (recommended)
python3 printify_tool.py create my_listing.json --publish

# Create and go live immediately
python3 printify_tool.py create my_listing.json --publish --active
```

## Features

| Feature | Details |
|---------|---------|
| **Draft-first publishing** | `--publish` sends `visible: false` (Hide in Store) so listings land in Etsy Drafts |
| **Free economy shipping** | Enabled by default via `free_shipping: true` in config |
| **Large image handling** | Auto-compresses files over 12 MB before upload (original untouched) |
| **Format support** | Portrait / landscape (Semi Glossy, 9 sizes) and square (Satin, 6 sizes) |
| **Validation** | Title ≤ 140 chars, ≤ 13 tags, each tag ≤ 20 chars |

## Known Limitations

- **Style & Room** (Contemporary, Bedroom, etc.) are Etsy-only attributes — set them manually in Etsy after publishing.
- **Printify API** does not expose every UI toggle; draft mode and free shipping are handled via documented API fields.
- **Listing JSON files** with local image paths are gitignored; only `listing.example.json` is tracked.

## Security

Never commit secrets. The following are excluded via `.gitignore`:

- `printify/.env` — API token
- `printify/config.json` — shop-specific IDs
- `printify/listing_*.json` — generated listings with local paths

If a token is ever exposed, revoke it immediately in Printify and generate a new one.

## License

Private workflow tooling. Use and adapt for your own shop.
