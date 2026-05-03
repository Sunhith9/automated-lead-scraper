# Simple Lead Generation Automation

## Approach & Tools Used
For this assignment, I created a Python automation script that programmatically collects business lead data from a public dataset (OpenBreweryDB API), simulating real-world lead gathering. I used `requests` for data extraction and `pandas` for robust data cleaning (dropping duplicates and handling missing values). Finally, the clean data is exported to an Excel file using `openpyxl`.

## Bonus Features Implemented
1. **Email Format Generation**: Automatically generates a professional contact email (e.g., `contact@domain.com`) based on the company's website.
2. **Basic Automation Trigger**: Integrated the `schedule` library to allow running the scraper automatically on a daily schedule (can be triggered with the `--schedule` flag).

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the script:
   ```bash
   python lead_generation.py
   ```
   *To run the script in scheduled mode (every 24 hours), use `python lead_generation.py --schedule`*
