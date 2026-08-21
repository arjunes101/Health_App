from flask import Flask, jsonify, render_template, request
from datetime import datetime
app = Flask(__name__)
@app.route('/')
def home():
    days_of_week = datetime.today().strftime('%A')
    current_time = datetime.today()
    return render_template('index.html', days_of_week=days_of_week, current_time=current_time)
@app.route('/health')
def health():
    days_of_week = datetime.today().strftime('%A')
    current_time = datetime.today()
    return render_template('index2.html', days_of_week=days_of_week, current_time=current_time)
votes = {}

@app.route("/vote/<name>")
def vote(name):
    votes[name] = votes.get(name, 0) + 1
    return jsonify({
        "message": f"Vote recorded for {name}",
        "candidate": name,
        "votes": votes[name]
    })

@app.route("/results")
def results():
    return jsonify(votes)


@app.route("/reset")
def reset_votes():
    votes.clear()
    return jsonify({"message": "All vote counts have been reset."}), 200

passwords = {}

@app.route("/add", methods=["POST"])
def add_password():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "A JSON body is required."}), 400

    username = data.get("username")
    password = data.get("password")

    if not isinstance(username, str) or not username.strip():
        return jsonify({"error": "A non-empty username is required."}), 400

    if not isinstance(password, str) or not password:
        return jsonify({"error": "A non-empty password is required."}), 400

    is_new_user = username not in passwords
    passwords[username] = password

    return jsonify({
        "message": "Password stored successfully.",
        "username": username
    }), 201 if is_new_user else 200


@app.route("/get/<username>", methods=["GET"])
def get_password(username):
    if username not in passwords:
        return jsonify({
            "error": f"Username '{username}' was not found."
        }), 404

    return jsonify({
        "username": username,
        "password": passwords[username]
    }), 200
@app.route("/delete/<username>", methods=["DELETE"])
def delete_password(username):
    if username not in passwords:
        return jsonify({
            "error": f"Username '{username}' was not found."
        }), 404

    del passwords[username]
    return jsonify({
        "message": f"Password record for '{username}' was deleted."
    }), 200

if __name__ == '__main__':
    app.run(debug=True)

