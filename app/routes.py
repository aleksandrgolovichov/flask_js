
from app import app
from flask import render_template

@app.route('/', methods=['GET', 'POST'])
def index():
    form = Orderform()
    return render_template("index.html", form=form)