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
if __name__ == '__main__':
    app.run(debug=True)

