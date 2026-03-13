# Client Data Validator & Geo Enrichment CLI Tool

A Python-based CLI tool to **validate and enrich client address records from a CSV file**.

The tool checks required fields, validates locality/postcode combinations, fetches geographic coordinates using the **OpenCage Geocoding API**, and produces a cleaned structured output.

---

# Features

* Validate presence of essential client fields
* Check valid locality and 4-digit postcode format
* Fetch residential address coordinates using OpenCage API
* Skip incomplete or invalid rows
* Output cleaned and enriched CSV file
* Includes unit tests for core logic

---

# Project Structure

```
client-data-validator-geo-cli
│
├── cli.py               # CLI entry point
├── processor.py         # CSV validation and processing
├── geocoder.py          # Coordinates fetch using OpenCage API
├── utils.py             # Locality/postcode validation
├── test_processor.py    # Unit tests
├── requirements.txt     # Dependencies
├── cleaned_top_200.csv  # Sample input
├── output.csv           # Cleaned output (generated)
├── .env                 # API key configuration (not committed)
└── README.md            # Project documentation
```

---

# Getting Started

## 1. Clone the repository

```
git clone https://github.com/AnshulSinglaBluebash/client-data-validator-geo-cli.git
cd client-data-validator-geo-cli
```

---

## 2. Create and activate virtual environment

Windows

```
python -m venv venv
venv\Scripts\activate
```

Linux / Mac

```
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

## 4. Set OpenCage API key

Create a `.env` file in the project root:

```
OPENCAGE_API_KEY=your_api_key_here
```

Or set manually:

```
export OPENCAGE_API_KEY="your_api_key"
```

---

# Run the CLI Tool

```
python cli.py cleaned_top_200.csv > output.csv
```

This will generate a cleaned CSV file containing validated addresses and latitude/longitude coordinates.

---

# Run Unit Tests

```
python -m unittest test_processor.py
```

---

# Requirements

* Python 3.7+
* requests

Install with:

```
pip install -r requirements.txt
```

---

# OpenCage API

This project uses the **OpenCage Geocoder API**.
Register for a free API key at:

https://opencagedata.com

---

# Author

**Anshul Singla**


