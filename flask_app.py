
import json
import time
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    with open("content.json") as f:
        profile = json.load(f)
    return render_template("index.html", p=profile, v=int(time.time()))

