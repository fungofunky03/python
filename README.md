# NEC Codex — Electrical Code Lookup

Keyword and article-number search over a curated set of National Electrical Code
(NEC) references, with relevance ranking.

## Components

| File                  | Purpose                                                        |
| --------------------- | ------------------------------------------------------------- |
| `nec_code_lookup.py`  | Core engine — `NECCodeLookup` with keyword/fuzzy ranking + CLI |
| `app.py`              | Flask web server reusing the engine via `/api/search`          |
| `templates/index.html`| The web interface                                              |
| `docs/design-guideline.md` | Design system for the interface                          |

The engine is the single source of truth; the web layer is a thin presentation
shell on top of it.

## Run the CLI

```bash
python nec_code_lookup.py
```

## Run the web interface

```bash
pip install -r requirements.txt
python app.py
# open http://127.0.0.1:5000
```

Search by plain-language keywords (e.g. *"motor protection"*, *"grounding"*) or
switch to **ARTICLE №** mode to jump straight to an article (e.g. `250`).
Results are ranked by relevance, each shown with its article, section, summary,
keywords, and a relevance meter.
