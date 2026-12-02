from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate_profile():
    data = request.get_json()

    name = data.get("name", "").strip()
    bio = data.get("bio", "").strip()
    image = data.get("image", "").strip()

    if not name or not bio or not image:
        return jsonify({"error": "All fields are required"}), 400

    return jsonify({
        "name": name,
        "bio": bio,
        "image": image
    })
if __name__ == "__main__":
    app.run(debug=False)
