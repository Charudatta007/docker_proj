from flask import Flask, jsonify, render_template

app = Flask(__name__)

crew = [
    {
        "name": "Monkey D. Luffy",
        "role": "Captain",
        "image": "https://upload.wikimedia.org/wikipedia/en/c/cb/Monkey_D_Luffy.png"
    },
    {
        "name": "Roronoa Zoro",
        "role": "Swordsman",
        "image": "https://upload.wikimedia.org/wikipedia/en/3/3e/Roronoa_Zoro.png"
    },
    {
        "name": "Nami",
        "role": "Navigator",
        "image": "https://upload.wikimedia.org/wikipedia/en/9/9e/Nami.png"
    },
    {
        "name": "Usopp",
        "role": "Sniper",
        "image": "https://upload.wikimedia.org/wikipedia/en/1/16/Usopp.png"
    },
    {
        "name": "Sanji",
        "role": "Cook",
        "image": "https://upload.wikimedia.org/wikipedia/en/6/6f/Sanji.png"
    },
    {
        "name": "Tony Tony Chopper",
        "role": "Doctor",
        "image": "https://upload.wikimedia.org/wikipedia/en/5/5e/Tony_Tony_Chopper.png"
    },
    {
        "name": "Nico Robin",
        "role": "Archaeologist",
        "image": "https://upload.wikimedia.org/wikipedia/en/4/4b/Nico_Robin.png"
    },
    {
        "name": "Franky",
        "role": "Shipwright",
        "image": "https://upload.wikimedia.org/wikipedia/en/5/5a/Franky.png"
    },
    {
        "name": "Brook",
        "role": "Musician",
        "image": "https://upload.wikimedia.org/wikipedia/en/4/4f/Brook.png"
    },
    {
        "name": "Jinbe",
        "role": "Helmsman",
        "image": "https://upload.wikimedia.org/wikipedia/en/2/2b/Jinbe.png"
    }
]
# API
@app.route("/api/crew", methods=["GET"])
def get_crew():
    return jsonify({
        "status": "success",
        "data": crew
    })

# UI
@app.route("/")
def home():
    return render_template("index.html", crew=crew)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
