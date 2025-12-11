#!/usr/bin/env python3

from pathlib import Path

from flask import Flask, g, redirect, request

from mod_hello import mod_hello
from mod_user import mod_user
from mod_posts import mod_posts
from mod_mfa import mod_mfa
from mod_csp import mod_csp
from mod_api import mod_api

import libsession

app = Flask('vulpy')
app.config['SECRET_KEY'] = '123aa8a93bdde342c871564a62282af857bda14b3359fde95d0c5e4b321610c1'

app.register_blueprint(mod_hello, url_prefix='/hello')
app.register_blueprint(mod_user, url_prefix='/user')
app.register_blueprint(mod_posts, url_prefix='/posts')
app.register_blueprint(mod_mfa, url_prefix='/mfa')
app.register_blueprint(mod_csp, url_prefix='/csp')
app.register_blueprint(mod_api, url_prefix='/api')

csp_file = Path(__file__).parent / 'csp.txt'
# A safe default CSP to apply when no csp.txt is provided
DEFAULT_CSP = "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'self'; object-src 'none'"

# Load CSP from file if present, otherwise use the default
csp = DEFAULT_CSP
if csp_file.is_file():
    csp = ''
    with csp_file.open() as f:
        for line in f:
            if line.startswith('#'):
                continue
            line = line.strip()
            if line:
                if csp:
                    csp += ' '
                csp += line
    print('CSP:', csp)

@app.route('/')
def do_home():
    return redirect('/posts')

@app.before_request
def before_request():
    g.session = libsession.load(request)

@app.after_request
def add_csp_headers(response):
    response.headers['Content-Security-Policy'] = csp
    return response

app.run(debug=False, host='0.0.0.0', port=5001, extra_files='csp.txt')

