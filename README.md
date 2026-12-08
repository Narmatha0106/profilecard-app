# Profile card generator

A form (name, bio, image URL) is sent as JSON to a Flask backend. The server validates it and returns JSON, and the page builds a styled profile card from that response.

## Screenshots

**Valid submission.** The bio `<b>hi</b>` and `<script>` are shown exactly as typed, not run as HTML.

![Valid submission](docs/valid-submission.png)

**Invalid submission.** An `http://` image URL is rejected by the server (HTTP 400) and the message is shown under the field.

![Invalid submission](docs/invalid-submission.png)

## Requirements

- Python 3.9 or newer
- pip

## Setup

```bash
git clone https://github.com/Narmatha0106/profilecard-app.git
cd profilecard-app

python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -r requirements.txt  # installs Flask
```

## Run

```bash
python app.py
```

Open <http://127.0.0.1:5000> in your browser.

## API

`POST /profile` with a JSON body:

```json
{ "name": "Asha Raman", "bio": "Designer and maker.", "image_url": "https://example.com/asha.png" }
```

| Status | Meaning | Body |
|--------|---------|------|
| `200`  | Valid | The cleaned `name`, `bio` and `image_url` |
| `400`  | Invalid | `{"error": "first message", "errors": {"field": "message"}}` |

### Validation rules (checked on the server)

- `name`, `bio` and `image_url` are all required (spaces only counts as empty).
- `name`: up to 60 characters.
- `bio`: up to 300 characters.
- `image_url` must start with `https://` and contain a host name.
- All fields must be text. Surrounding spaces are trimmed.

Try it without the browser:

```bash
curl -i -X POST http://127.0.0.1:5000/profile \
  -H "Content-Type: application/json" \
  -d '{"name":"Asha","bio":"Hi","image_url":"http://example.com/a.png"}'
# HTTP/1.1 400 ... {"error":"Image URL must start with https://", ...}
```

## How user text stays safe

The card is built in JavaScript from the server's JSON response. Name and bio are set with `textContent`, never `innerHTML`, so `<b>hi</b>` appears as typed. Only `https://` image URLs are accepted, which blocks `javascript:` links. If the image can't load, the card shows the first letter of the name instead.

## Project layout

```
app.py                  Flask app, POST /profile, validation
templates/index.html    Form, error messages and card rendering
requirements.txt
docs/                   Screenshots used in this README
```
