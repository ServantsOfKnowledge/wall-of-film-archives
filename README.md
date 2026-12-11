# Wall of Film Archives

[![Wall of Film Archives: a world map of the film archives and cinémathèques in the guide](assets/og.png)](https://servantsofknowledge.github.io/wall-of-film-archives/)

**The world's film archives, cinémathèques, film museums and audiovisual archives on one map and one wall: where films are kept, restored and shown again.**

It is a sister of **[Wall of Archives](https://servantsofknowledge.github.io/wall-of-archives/)**, **[Wall of Galleries](https://servantsofknowledge.github.io/wall-of-galleries/)**, **[Wall of Museums](https://servantsofknowledge.github.io/wall-of-museums/)**, **[Wall of Libraries](https://servantsofknowledge.github.io/wall-of-libraries/)** and **[Wall of Theatres](https://servantsofknowledge.github.io/wall-of-theatres/)**, and is built the same way: one static site, no account, no ads, works offline after the first visit. A free project of [Servants of Knowledge](https://servantsofknowledge.in/).

## What you can do with it

| You want to… | Where to go |
|---|---|
| See every film archive and cinémathèque on a world map, zoom into a city | **Map** |
| Browse hand-picked archives by region, as a wall of boxes | **Wall** |
| Filter by kind: film archives, cinémathèques, film museums, sound and TV archives, restoration foundations, film institutes | The chips under the tabs |
| Find festivals of restored films: Il Cinema Ritrovato, Pordenone, Festival Lumière, IFFK | **Events** |
| Find reading rooms and film collections you can watch online | **Events → Any time** |
| Get a surprise, stamp a passport, find archives near you | **Surprise me**, **Passport**, **Map → Archives near me** |

Links are shareable: `#map`, `#events`, and `#a-nfai` opens one archive.

## Data: all built by GitHub Actions

- **The wall** (`data/filmarchives.json`) is built from the hand-picked list in `tools/filmarchives.py`.
- **The world map** (`data/world-filmarchives.json`, `tools/world_filmarchives.py`): every item on Wikidata that is a film archive, cinémathèque, film museum, audiovisual, sound or television archive (or a subclass), plus every FIAF member, with a location. Root classes are found by their English label at run time.
- `.github/workflows/world-filmarchives.yml` (weekly, and on any push to these tools) rebuilds both, then adds cities and states (`places.py`), photos, websites and logos from Wikidata (`photos.py`, `logos.py`). `news.yml` (daily) fills `data/news.json`; `photo-copies.yml` (weekly) keeps credited copies of the wall's photos.

The world layer ships empty: the first push fills it.

## Add an archive or an event

Add a row to `A` (or an event to `DAYS`) in `tools/filmarchives.py` and push or open a pull request; the Action rebuilds the data. Archives added on Wikidata reach the map at the next weekly refresh.

## Run it

Any static server: `python3 -m http.server` in this folder, then open http://localhost:8000. To publish, turn on GitHub Pages from the root of the main branch.

## Licence

Code: MIT. Data: see [LICENSE-DATA.md](LICENSE-DATA.md).
