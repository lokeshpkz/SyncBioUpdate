# SyncBioUpdate

**Flask API for Profile Bio Updates via Dynamic Protobuf & AES-CBC**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3-000000.svg)](https://flask.palletsprojects.com/)

SyncBioUpdate is a compact Python Flask REST API that dynamically constructs Protocol Buffer descriptors, validates emoji/character input, encrypts payloads using AES-CBC, and dispatches profile bio updates across regional endpoints.

> **Disclaimer:** Provided for educational and research purposes only.

---

## Features

- **Dynamic Protobuf Descriptors**: Builds `Data` and `EmptyMessage` protobuf classes at runtime without external `.proto` compilation steps.
- **Multi-Region Routing**: Maps regional codes (`ind`, `br`, `us`, `na`, `sac`, and fallback) to their corresponding endpoints.
- **AES-CBC Encryption**: Pads and encrypts serialized payloads using `pycryptodome`.
- **Emoji Validation**: Validates text input using `emoji` before encoding.

---

## Requirements

- Python 3.10+
- Dependencies in `requirements.txt` (`Flask`, `requests`, `pycryptodome`, `protobuf`, `emoji`, `gunicorn`)

---

## Getting Started

1. **Clone the repository**
   ```bash
   git clone https://github.com/lokeshpkz/SyncBioUpdate.git
   cd SyncBioUpdate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server**
   ```bash
   python main.py
   ```

---

## API Endpoints

### Update Bio
`GET /update_bio?access_token=<token>&bio=<text>`

| Parameter | Required | Description |
| --- | --- | --- |
| `access_token` | Yes | Account access token |
| `bio` | Yes | New bio text |

---

## Contributing & Security

- See [CONTRIBUTING.md](CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Report security issues privately via [SECURITY.md](SECURITY.md).

## License

Licensed under the [MIT License](LICENSE).
