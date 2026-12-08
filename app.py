from urllib.parse import urlparse

from flask import Flask, jsonify, render_template, request

NAME_MAX = 60
BIO_MAX = 300
URL_MAX = 500

app = Flask(__name__)


def validate_profile(data):
    """Return (clean_data, errors). errors maps field name -> message."""
    errors = {}
    clean = {}

    if not isinstance(data, dict):
        return None, {"form": "Send the form data as a JSON object."}

    for field in ("name", "bio", "image_url"):
        value = data.get(field)
        if value is not None and not isinstance(value, str):
            errors[field] = "This field must be text."
        else:
            clean[field] = (value or "").strip()

    # Required fields
    labels = {"name": "Name", "bio": "Bio", "image_url": "Image URL"}
    for field, label in labels.items():
        if field not in errors and not clean[field]:
            errors[field] = f"{label} is required."

    # Length limits
    if "name" not in errors and len(clean["name"]) > NAME_MAX:
        errors["name"] = f"Name must be {NAME_MAX} characters or fewer."
    if "bio" not in errors and len(clean["bio"]) > BIO_MAX:
        errors["bio"] = (
            f"Bio must be {BIO_MAX} characters or fewer "
            f"(you entered {len(clean['bio'])})."
        )

    # Image URL: must start with https:// and look like a real URL
    if "image_url" not in errors:
        url = clean["image_url"]
        parsed = urlparse(url)
        if not url.lower().startswith("https://"):
            errors["image_url"] = "Image URL must start with https://"
        elif not parsed.netloc or any(ch.isspace() for ch in url):
            errors["image_url"] = "Image URL isn't a valid web address."
        elif len(url) > URL_MAX:
            errors["image_url"] = f"Image URL must be {URL_MAX} characters or fewer."

    return clean, errors


@app.get("/")
def index():
    return render_template("index.html", name_max=NAME_MAX, bio_max=BIO_MAX)


@app.post("/profile")
def create_profile():
    data = request.get_json(silent=True)
    clean, errors = validate_profile(data)
    if errors:
        first = next(iter(errors.values()))
        return jsonify(error=first, errors=errors), 400
    return jsonify(
        name=clean["name"], bio=clean["bio"], image_url=clean["image_url"]
    ), 200


if __name__ == "__main__":
    app.run(debug=True)
