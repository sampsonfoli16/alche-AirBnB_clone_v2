#!/usr/bin/python3
"""Starts a Flask web application displaying states or a single state."""
from flask import Flask, render_template
from models import storage
from models.state import State

app = Flask(__name__)


@app.teardown_appcontext
def teardown_db(exception):
    """Close the current storage session after each request."""
    storage.close()


@app.route("/states", strict_slashes=False)
@app.route("/states/<id>", strict_slashes=False)
def states(id=None):
    """Render all states or a specific state and its cities by id."""
    all_states = storage.all(State)
    if id is None:
        sorted_states = sorted(all_states.values(), key=lambda s: s.name)
        return render_template("9-states.html", states=sorted_states, id=None)
    state = all_states.get("State.{}".format(id))
    return render_template("9-states.html", state=state, id=id)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
