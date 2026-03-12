📆 Client Data Validator & Geo Enrichment CLI Tool
A Python-based CLI tool to validate and enrich client address records from a CSV file. It ensures required fields are present, validates locality/postcode combinations, fetches geographic coordinates using the OpenCage API, and produces a clean structured output.

✅ Features
Validates presence of essential client fields
Checks for valid locality and 4-digit postcode format
Fetches residential address coordinates using OpenCage API
Skips incomplete or invalid rows
Outputs cleaned and enriched CSV file
Includes unit tests for core logic
📁 Project Structure
.
├── cli.py                  # CLI entry point
├── processor.py            # CSV validation and processing
├── geocoder.py             # Coordinates fetch using OpenCage API
├── utils.py                # Locality/postcode validation
├── test_processor.py       # Unit tests
├── requirements.txt        # Dependencies
├── cleaned_top_200.csv     # Sample input
├── output.csv              # Cleaned output (generated)
├── .env                    # API key configuration (not committed)
└── README.md               # Project documentation
🚀 Getting Started
1. Clone the repository
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
2. Create and activate a virtual environment
python3 -m venv venv
source venv/bin/activate
3. Install dependencies
pip install -r requirements.txt
4. Set your OpenCage API key
Create a .env file in the project root with the following:

OPENCAGE_API_KEY=your_api_key_here
Or set it manually:

export OPENCAGE_API_KEY="your_api_key"
5. Run the CLI tool
python cli.py cleaned_top_200.csv > output.csv
6. Run unit tests
python -m unittest test_processor.py
📆 Requirements
Python 3.7+
requests
Install them with:

pip install -r requirements.txt
🔐 OpenCage API
This project uses the OpenCage Geocoder API. You must register for a free API key and export it as an environment variable:

export OPENCAGE_API_KEY="your_api_key"
Alternatively, store it in a .env file for local development.

