from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/skills")
def skills():
    return jsonify({
        "skills": [
            "Linux",
            "Docker",
            "Jenkins",
            "Ansible",
            "Git & GitHub",
            "AWS Basics"
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

