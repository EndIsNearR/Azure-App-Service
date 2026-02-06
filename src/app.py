from flask import Flask, jsonify, request

app = Flask(__name__)


@app.get("/")
def home():
    colors = ["red", "green", "blue"]
    selected = request.args.get("color", "white").lower()
    if selected not in colors:
        selected = "white"

    options = "".join(
        f"<option value=\"{c}\"{' selected' if c == selected else ''}>{c.title()}</option>"
        for c in colors
    )

    return (
        "<!doctype html>"
        "<html lang='en'>"
        "<head><meta charset='utf-8'><title>Color Picker</title></head>"
        f"<body style='margin:0; font-family:Arial, sans-serif; background:{selected};'>"
        "<div style='padding:24px;'>"
        "<h2>Pick a background color</h2>"
        "<form method='get'>"
        f"<select name='color'>{options}</select>"
        "<button type='submit' style='margin-left:8px;'>Apply</button>"
        "</form>"
        "<p style='margin-top:16px;'>"
        "Available colors: Red, Green, Blue.</p>"
        "</div></body></html>"
    )


@app.get("/health")
def health():
    return jsonify(status="healthy")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)