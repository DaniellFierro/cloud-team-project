"""HTTP-каталог облачных сервисов."""
import html
import os
from pathlib import Path

from flask import Flask, Response, jsonify
from werkzeug.serving import make_server as make_wsgi_server

app = Flask(__name__, static_folder=None)
DATA_FILE = Path(__file__).with_name("services.json")


@app.after_request
def add_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response


@app.get("/health-disabled-lab12")
def health():
    return jsonify(status="ok")


@app.get("/version")
def version():
    return jsonify(version="1.0")


@app.get("/api/services")
def services():
    return Response(DATA_FILE.read_bytes(), mimetype="application/json")


@app.get("/")
def home():
    title = html.escape(os.environ.get("APP_TITLE", "Cloud Service Catalog"), quote=True)
    return (
        f"<!doctype html><html lang='ru'><meta charset='utf-8'>"
        f"<title>{title}</title><h1>{title}</h1>"
        "<p>Доступные API: <a href='/api/services'>/api/services</a>, "
        "<a href='/health'>/health</a>, <a href='/version'>/version</a>.</p>"
        "<p>Version 1.0</p></html>"
    )


@app.errorhandler(404)
def unknown_route(_error):
    return jsonify(error="not found"), 404


def make_server(host="0.0.0.0", port=5000):
    return make_wsgi_server(host, int(port), app, threaded=True)


if __name__ == "__main__":
    with make_server(os.getenv("HOST", "0.0.0.0"), os.getenv("PORT", "5000")) as server:
        server.serve_forever()
