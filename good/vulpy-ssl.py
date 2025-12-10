#!/usr/bin/env python3

from flask import Flask, g, redirect, request
from mod_hello import mod_hello
from mod_user import mod_user
from mod_posts import mod_posts
from mod_mfa import mod_mfa

import libsession
import os
import tempfile
from pathlib import Path

app = Flask('vulpy')

app.config['SECRET_KEY'] = os.getenv("APP_SECRET_KEY", "change-me-in-prod")

app.register_blueprint(mod_hello, url_prefix='/hello')
app.register_blueprint(mod_user, url_prefix='/user')
app.register_blueprint(mod_posts, url_prefix='/posts')
app.register_blueprint(mod_mfa, url_prefix='/mfa')


@app.route('/')
def do_home():
    return redirect('/posts')


@app.before_request
def before_request():
    g.session = libsession.load(request)


# --- SECURE SSL CONTEXT FIX ---
# Use environment variables OR safe temp directory
cert_file = os.getenv("SSL_CERT_FILE")
key_file = os.getenv("SSL_KEY_FILE")

# If no env variables → create temporary secure files
if not cert_file or not key_file:
    temp_dir = tempfile.gettempdir()
    cert_file = Path(temp_dir) / "acme.cert"
    key_file = Path(temp_dir) / "acme.key"

    # Ensure files exist OR handle missing securely
    if not cert_file.exists() or not key_file.exists():
        raise FileNotFoundError(
            "Missing SSL certificate files. Set SSL_CERT_FILE and SSL_KEY_FILE env variables."
        )

ssl_context = (str(cert_file), str(key_file))

app.run(debug=False, host='127.0.0.1', ssl_context=ssl_context)
