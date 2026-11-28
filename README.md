# Drinks Quiz

Two pages, linked by the tabs at the top:

- **Bottles** (`index.html`): brand-and-category flashcards
- **Photos** (`photos.html`): every bottle with its photo; swap, add, remove or flag photos (commits to this repo with a GitHub token you paste once)
- **Drinks** (`drinks.html`): random 1–3 drink order tickets for practicing the 50 packet recipes plus 10 optional extras, with shot rounds, self-grading, missed-drink drilling, an optional timer, and optional recipe check (glass, pour, garnish, straw)

## Bottles

Flashcards for the Minnesota School of Bartending brand-and-category test: 185 beers, wines, and call liquors. Each card shows the brand (with a pronunciation guide where needed); flip it to see the category and a photo of the bottle.

- Filter by Beer / Wine / Liquor
- Tap to flip, then mark **Got it** or **Missed it**
- Drill only the cards you missed at the end
- Keyboard: Space flips, → / 1 = got it, ← / 2 = missed

Photos live in `img/<id>.jpg`, listed in `img/photos.json` (version number for cache-busting, photo credit, and an optional `check` note). `index.html` loads them at runtime, so changing a photo needs no rebuild.

`src/` holds the card data (`cards.json`) and the template used to generate `index.html` (`python3 src/build.py`).

Photo credits: some bottle photos come from Wikimedia Commons and Open Food Facts (CC BY-SA); the rest are product photos.
