from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/experience")
def experience():
    return jsonify({
        "role": "Junior DevOps Engineer",
        "experience": [
            "Linux system administration",
            "CI/CD pipeline monitoring",
            "Docker container management",
            "Job scheduling and automation"
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

