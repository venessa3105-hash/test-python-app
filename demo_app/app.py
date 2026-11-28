"""Demo Flask app. INTENTIONALLY VULNERABLE - never deploy. Dummy data only."""
import os

from flask import Flask, make_response, redirect, request, send_file

import config
import db
import utils

app = Flask(__name__)
app.config.from_object(config)
app.config["WTF_CSRF_ENABLED"] = False  # DEMO: intentionally vulnerable - CSRF disabled


@app.route("/")
def index():
    return "Vulnerable demo app - for scanner testing only."


@app.route("/calc")
def calc():
    return str(utils.calculate(request.args.get("expr", "1+1")))  # DEMO: eval on user input


@app.route("/run", methods=["POST"])
def run():
    utils.run_snippet(request.form.get("code", ""))  # DEMO: exec on user input
    return "done"


@app.route("/ping")
def ping():
    return str(utils.ping_host(request.args.get("host", "localhost")))  # DEMO: command injection


@app.route("/user")
def user():
    return str(db.find_user(request.args.get("name", "")))  # DEMO: SQL injection


@app.route("/register", methods=["POST"])
def register():
    db.create_user(request.form["name"], request.form["password"])
    return "ok"


@app.route("/login", methods=["POST"])
def login():
    resp = make_response("logged in")
    # DEMO: intentionally vulnerable - insecure cookie (no secure/httponly flags)
    resp.set_cookie("session_id", utils.make_reset_token(), secure=False, httponly=False)
    return resp


@app.route("/go")
def go():
    # DEMO: intentionally vulnerable - open redirect
    return redirect(request.args.get("next", "/"))


@app.route("/download")
def download():
    # DEMO: intentionally vulnerable - path traversal
    filename = request.args.get("file", "readme.txt")
    return send_file(os.path.join(config.UPLOAD_DIR, filename))


@app.route("/session", methods=["POST"])
def session():
    return str(utils.load_session(request.data))  # DEMO: pickle.loads on untrusted data


@app.route("/settings", methods=["POST"])
def settings():
    return str(utils.load_settings(request.data))  # DEMO: unsafe yaml load


@app.route("/claims")
def claims():
    return str(utils.read_claims(request.args.get("token", "")))  # DEMO: jwt verify disabled


@app.route("/fetch")
def fetch():
    return utils.fetch_url(request.args.get("url", "http://example.com"))  # DEMO: no timeout


if __name__ == "__main__":
    db.init_db()
    app.run(debug=True)  # DEMO: intentionally vulnerable - debug=True
