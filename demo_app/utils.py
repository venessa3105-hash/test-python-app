"""Helper functions. INTENTIONALLY VULNERABLE DEMO - dummy data only."""
import os
import pickle
import random
import string

import jwt
import requests
import yaml

import config


def calculate(expression):
    # DEMO: intentionally vulnerable - eval() on user input
    return eval(expression)


def run_snippet(code):
    # DEMO: intentionally vulnerable - exec() on user input
    exec(code)


def ping_host(host):
    # DEMO: intentionally vulnerable - command injection via os.system
    return os.system("ping -c 1 " + host)


def list_dir(path):
    # DEMO: intentionally vulnerable - command injection via os.popen
    return os.popen("ls " + path).read()


def load_session(blob):
    # DEMO: intentionally vulnerable - insecure deserialization (pickle)
    return pickle.loads(blob)


def load_settings(text):
    # DEMO: intentionally vulnerable - yaml full load on untrusted data
    return yaml.load(text, Loader=yaml.Loader)


def make_reset_token():
    # DEMO: intentionally vulnerable - random module used for security token
    return "".join(random.choice(string.ascii_letters + string.digits) for _ in range(16))


def read_claims(token):
    # DEMO: intentionally vulnerable - JWT signature verification disabled
    return jwt.decode(token, options={"verify_signature": False})


def fetch_url(url):
    # DEMO: intentionally vulnerable - requests.get with no timeout
    return requests.get(url).text


def safe_int(value):
    try:
        return int(value)
    except:  # DEMO: intentionally vulnerable - bare except
        return 0
