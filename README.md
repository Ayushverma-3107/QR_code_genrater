# QR Code Generator

A simple Python application for generating QR codes with a web interface using Streamlit.

## Features

- Generate QR codes from URLs or text
- Customize QR code color and background color
- Download generated QR codes as PNG images
- Simple web interface

## Installation

1. Clone or download this repository.
2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Web Interface (Recommended)

Run the Streamlit app:

```bash
streamlit run QR.py
```

Open your browser to the provided URL (usually http://localhost:8501) and use the interface to generate QR codes.

### Simple Script

For a basic QR code generation, run:

```bash
python app.py
```

This will generate a QR code for GitHub and save it as `GitHub.png`.

## Requirements

- Python 3.6+
- qrcode library
- Streamlit

## Troubleshooting

- If you encounter import errors, ensure all dependencies are installed via `pip install -r requirements.txt`.
- For Streamlit issues, make sure you have the latest version: `pip install --upgrade streamlit`.
- If the web app doesn't load, check that port 8501 is available or specify a different port: `streamlit run QR.py --server.port 8502`.

## License

This project is open source. Feel free to use and modify.