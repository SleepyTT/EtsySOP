---
name: etsy-print-listing
description: "Generate a complete, SEO-optimized Etsy listing for fine art photography prints (or other wall art prints). Use this skill whenever the user wants to create an Etsy listing, needs a title/description/tags for a print, wants to price a new print listing, or says things like \"help me list this on Etsy\", \"create an Etsy listing\", \"write product description for my print shop\". Always use this skill for any Etsy print shop listing task."
---

# Etsy Print Listing Generator

Generate a complete Etsy listing for a fine art photography (or illustration) print. This skill produces a polished, conversion-optimized listing based on a proven template.

---

## Inputs to collect from the user

Before generating, gather:

1. **Photo/artwork description** — subject, mood, colors, season, setting (or user uploads the image)
2. **Print format** — vertical, landscape or square? Default vertical sizes: 5×7", 8×10", 11×14", 12×16", 12×18", 16×20", 18×24", 20×30", 24×36", landscape sizes:7x5", 10x8", 14x11", 16x12", 18x12", 20x16", 24x18", 30x20", 36x24", square sizes: 8x8", 11x11", 12x12", 16x16", 20x20", 30x30"
3. **Shipping** — free shipping? Economy or expedited? US only or international?
4. **Printify production costs + Etsy fees** — to calculate pricing (ask user to share a screenshot or numbers if available)
5. **Any special attributes** — e.g. "giclée", "museum-grade paper", ship origin

**Default paper:** Depends on format — vertical/horizontal prints: Semi-Glossy (180–260 g/m²); square prints: Satin (210 g/m²). Do not ask about paper type unless user raises it.

**Default white border:** All prints include a small white border for easy matting and framing. Always include this in the description.

If the user uploads an image, analyze it to infer subject, mood, colors, and style automatically.

---

## Output to generate

Produce all five components below. Display them in a clean interactive widget with copy buttons.

---

### 1. TITLE

**Rules:**
- Max 140 characters
- Prefer a natural 70–95 character title; do not fill the 140-character limit just because space is available
- Most important keywords in first 40 characters (shown in search results)
- Use "and" not "&" (ampersand may not index correctly)
- Preferred format: `[Specific subject] Print | [Medium/style phrase], [Primary decor/search phrase]`
- Use one short separator (`|`) and one comma section at most; avoid long chained keyword lists
- Put the exact subject first, then the strongest medium/style phrase, then one decor/search phrase
- Gift keywords are optional; include one only when it sounds natural and fits the artwork
- Do not force paper/finish words, size/orientation words, or "Fine Art" into the title unless they add real buyer value
- Do not use misleading names for visual resemblance. If a photo only looks like an eclipse, sun, sky, mountain, or flower but is not actually that subject, describe the visual truth instead (e.g. "Abstract Orange Circle Print" rather than "Solar Eclipse Print")
- Avoid repeating generic words such as "poster", "wall art", "decor", "gift", "fine art", or "photography" more than needed
- Titles should feel like something a buyer would click, not a full tag list

**Example:**
> Sparrow Cherry Blossom Print | Sakura Bird Photography, Spring Wall Art

**Good title patterns:**
- Mount Fuji Cherry Blossom Print | Spring Sakura Japan Photography Wall Art
- Japanese Zen Garden Print | Moss Pond Photography, Green Wall Art
- Abstract Orange Circle Print | Minimal Light Photography, Warm Modern Wall Art

**Avoid:**
- Titles that run close to 140 characters with many comma-separated SEO phrases
- Titles that imply an inaccurate subject because it might search better
- Template-heavy endings like "Fine Art Gift, Nature Photography Wall Decor, Photo Gift" on every listing

---

### 2. DESCRIPTION

Use this exact structure, with emoji section dividers:

```
100% Original Design!
✦ [Evocative Title] — Fine Art Photography Print

[2–3 sentences: paint a picture of the scene, mood, and feeling. Use sensory language. End with who it's perfect for.]

——————————————————————
🖨️ PRINT DETAILS
——————————————————————
• Museum-grade archival paper for long-lasting, non-yellowing prints
• Giclée printing for bright, fade-resistant color
• The semi-gloss paper renders sharper details and richer whites
• Sizes available: 5×7", 8×10", 11×14", 12×16", 12×18", 16×20", 18×24", 20×30", 24×36"; slight size tolerance +/- 1/16"; Each print features a small white border, making it easy to mat and frame
• Paper weight: Semi-Glossy 180–260 g/m²
• Indoor use only; sourced from USA and Japan

——————————————————————
🚚 SHIPPING
——————————————————————
• Free Economy Shipping included in the US
• Orders typically ship within 2–5 business days
• Arrives in protective packaging to prevent bends or damage

——————————————————————
🖼️ DISPLAY IDEAS
——————————————————————
• [4 specific room/use suggestions relevant to the artwork's mood]
• Makes a thoughtful gift for [relevant audience]

——————————————————————
❓ QUESTIONS?
——————————————————————
Feel free to message me — I'm happy to help you find the perfect print for your space.

——————————————————————
👋 Care instructions
——————————————————————
If the print does gather any dust, you may wipe it off gently with a clean, dry cloth.

© All images are my own original photography. Please do not reproduce or redistribute without permission.
```

**Rules:**
- Opening paragraph: 2–3 sentences max, sensory and emotional, no bullet points
- Never fabricate technical specs — only include what the user confirms
- "Ships from USA 🇺🇸" should be added as first line before the title for conversion boost
- Paper depends on format: Semi-Glossy for vertical/horizontal prints, Satin (210 g/m²) for square prints — never mention matte or other paper types
- For square prints, adapt the PRINT DETAILS section: replace the semi-gloss bullet with satin language (e.g. "The satin finish renders rich color with a soft, low-glare sheen") and use "Paper weight: Satin 210 g/m²"
- White border line is always included — do not omit it
- Size list is always the full list for the format: 9 sizes for vertical and landscape, 6 sizes for square (8x8" through 30x30"); do not modify unless user explicitly offers different sizes
- Keep copyright line always at the very end

---

### 3. TAGS (13 tags)

**Rules:**
- Exactly 13 tags (Etsy maximum)
- Each tag max 20 characters including spaces
- No duplicate concepts — each tag should target a different search intent
- Mix: subject tags + style tags + format tags + gift tags + room tags
- Do NOT use tags that mislead about the subject (e.g. "japanese print" for a photo that isn't specifically Japanese)
- Avoid tags that are near-identical to each other (e.g. "square art print" + "square photo print" = wasted slot)
- Prefer specific long-tail tags over repeating broad shop-wide tags on every listing
- Use "housewarming gift" instead of "house warming gift" when an occasion gift tag is appropriate
- Do not overuse the same generic tags across the whole shop (e.g. "fine art photography", "nature lover gift", "fine art wall decor"); keep them only when they are among the strongest search intents for that piece

**Tag slot strategy:**
| Slot | Type | Example |
|------|------|---------|
| 1 | Primary subject | cherry blossom print |
| 2 | Secondary subject | nature photo print |
| 3 | Format | square art print |
| 4 | Room/decor | spring wall decor |
| 5 | Style combo | botanical bird print |
| 6 | Medium | fine art photography |
| 7 | Format variant | square wall art |
| 8 | Gift use | bird lover gift |
| 9 | Paper/finish | semi gloss print |
| 10 | Occasion gift | housewarming gift |
| 11 | Style/decor combo | floral bird decor |
| 12 | Broad gift | nature lover gift |
| 13 | Broad style | fine art wall decor |

Treat this table as a starting mix, not a rigid template. Replace weak generic slots with more specific subject, place, color, mood, or decor terms when those are more accurate.

---

### 4. STYLE & ROOM SELECTIONS

**Style (pick 1):**
- Default to **Contemporary** for clean, realistic photography — broadest audience
- Use **Minimalist** if the composition has heavy negative space / very sparse subject
- Use **Bohemian & Eclectic** only if the subject is heavily floral, earthy, or boho in palette

**Rooms (multi-select):**
Always include: **Bedroom, Living Room, Office, Entryway**
Add **Nursery** if: soft colors, animals, nature, non-threatening subject
Add **Kids** if: bright, playful, animals
Skip: Bar, Garage, Game Room, Man Cave, Laundry (unless artwork clearly fits)

---

### 5. PRICING

**Fixed prices for vertical, landscape and square:**
**Vertical**
| Size range | Retail price |
|-----------|--------------|
| 5×7" | 17.99 USD |
| 8×10" | 19.99 USD |
| 11×14" | 29.99 USD |
| 12×16" | 37.99 USD |
| 12×18" | 39.99 USD |
| 16×20" | 41.99 USD |
| 18×24" | 43.99 USD |
| 20×30" | 47.99 USD |
| 24×36" | 59.99 USD | 

**Landscape**
| Size range | Retail price |
|-----------|--------------|
| 7x5" | 17.99 USD |
| 10x8" | 19.99 USD |
| 14x11" | 29.99 USD |
| 16x12" | 37.99 USD |
| 18x12" | 39.99 USD |
| 20x16" | 41.99 USD |
| 24x18" | 43.99 USD |
| 30x20" | 47.99 USD |
| 36x24" | 59.99 USD | 

**Square**
| Size range | Retail price |
|-----------|--------------|
| 8x8" | 25.99 USD|
| 11x11" | 33.99 USD |
| 12x12" | 35.99 USD |
| 16x16" | 49.99 USD |
| 20x20" | 69.99 USD |
| 30x30" | 109.99 USD |

**Display:** Show a table with columns: Size | Retail | Production Cost | Etsy Fee | Payment Processing | Ship Cost | Net Profit | Margin | Status

---

## Output format

Present all five components in an interactive HTML widget with:
- Section headers for each component
- Copy buttons on title, description, and tags
- Color-coded margin badges on pricing table (green ✓ / yellow ⚠ / red ✗), benchmarked against tiered targets
- A brief overall score or summary at the top

After the widget, add a short text summary of any issues found and recommended fixes.

---

## Quality checklist (run before outputting)

- [ ] Title is under 140 chars and uses "and" not "&"
- [ ] Description has no spelling errors (watch: "Original" not "Orginal")
- [ ] Description uses the correct paper language for the format (Semi-Glossy for vertical/horizontal, Satin for square), never matte
- [ ] White border line is present in Print Details
- [ ] Size list matches the full 9-size vertical list (unless user specified otherwise)
- [ ] All 13 tags are under 20 characters
- [ ] No two tags are near-duplicates
- [ ] Tags don't misrepresent the subject
- [ ] Pricing uses tiered margin targets, not flat 60%
- [ ] Pricing uses the fixed price table according to the orientation.
- [ ] Prices are strictly increasing with size
- [ ] Style selection is justified
- [ ] Room selections match the artwork's mood
