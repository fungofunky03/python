"""Flask web application exposing the NEC code lookup as a beautiful web interface.

Reuses the search logic from ``nec_code_lookup.py`` so the Python engine stays the
single source of truth — the web layer is a thin presentation shell on top of it.
"""

from flask import Flask, jsonify, render_template, request

from nec_code_lookup import NECCodeLookup

app = Flask(__name__)
lookup = NECCodeLookup()


def _serialize(ref, score):
    """Convert an NECReference + score into a JSON-friendly dict."""
    return {
        "article": ref.article,
        "section": ref.section,
        "title": ref.title,
        "description": ref.description,
        "keywords": ref.keywords,
        "score": round(score, 2),
    }


@app.route("/")
def index():
    """Serve the single-page interface."""
    return render_template("index.html", total=len(lookup.code_database))


@app.route("/api/search")
def search():
    """Search the NEC database by keywords or by article number.

    Query params:
        q:    free-text keyword query (e.g. "motor protection")
        mode: "keyword" (default) or "article"
    """
    query = (request.args.get("q") or "").strip()
    mode = (request.args.get("mode") or "keyword").strip().lower()

    if not query:
        return jsonify({"results": [], "mode": mode, "query": query})

    if mode == "article":
        refs = lookup.search_by_article(query)
        results = [_serialize(ref, 1.0) for ref in refs]
    else:
        scored = lookup.search_by_keywords(query)
        results = [_serialize(ref, score) for ref, score in scored]

    return jsonify({"results": results, "mode": mode, "query": query})


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
