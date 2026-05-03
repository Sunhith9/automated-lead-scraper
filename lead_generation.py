import requests
import pandas as pd
import schedule
import time
import os
import argparse
from urllib.parse import urlparse

def generate_email(name, website):
    """
    Bonus Feature: Email format generation.
    Generates a standard professional email format based on the company name and website.
    """
    if pd.isna(website) or not website:
        return pd.NA
        
    try:
        domain = urlparse(website).netloc.replace("www.", "")
        if domain:
            # Common formats: contact@domain.com or info@domain.com
            return f"contact@{domain}"
    except Exception:
        pass
    
    return pd.NA

def fetch_and_process_leads(output_file="leads_data.xlsx"):
    print("Starting lead data collection...")
    
    # 1. Scrape or collect data (using OpenBreweryDB API as a public dataset)
    # This provides realistic business data (companies)
    url = "https://api.openbrewerydb.org/v1/breweries?per_page=50"
    
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return False
        
    print(f"Collected {len(data)} raw entries. Processing...")
    
    # 2. Extract key fields
    extracted_data = []
    for item in data:
        # Handling missing values during extraction
        website = item.get("website_url")
        if not website:
            website = pd.NA
            
        location_parts = [item.get('city'), item.get('state_province'), item.get('country')]
        location = ", ".join([str(p) for p in location_parts if p])
        
        extracted_data.append({
            "Name": item.get("name"),
            "Website/LinkedIn": website,
            "Location": location if location else pd.NA
        })
        
    df = pd.DataFrame(extracted_data)
    
    # 3 & 4. Perform basic data cleaning
    print("Performing data cleaning...")
    
    # Generate Email format BEFORE dropping missing websites, just to show the feature
    # Then we will clean up
    df["Email"] = df.apply(lambda row: generate_email(row["Name"], row["Website/LinkedIn"]), axis=1)
    
    # Reorder columns to match requirements
    df = df[["Name", "Email", "Website/LinkedIn", "Location"]]
    
    initial_count = len(df)
    
    # Remove duplicates based on Name
    df.drop_duplicates(subset=["Name"], inplace=True)
    
    # Handle missing values: drop rows where Name or Website is missing, as they are essential for leads
    df.dropna(subset=["Name", "Website/LinkedIn"], inplace=True)
    
    final_count = len(df)
    print(f"Data cleaned. Removed {initial_count - final_count} invalid or duplicate entries.")
    
    # 3. Store the data in an Excel file automatically
    try:
        # Use openpyxl engine explicitly for writing to Excel
        df.to_excel(output_file, index=False, engine='openpyxl')
        print(f"Successfully saved {final_count} leads to {os.path.abspath(output_file)}")
        return True
    except Exception as e:
        print(f"Error saving to Excel: {e}")
        return False

def job():
    """Wrapper for the scheduled job"""
    print(f"\n--- Scheduled Run: {time.strftime('%Y-%m-%d %H:%M:%S')} ---")
    fetch_and_process_leads()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Lead Generation Automation")
    parser.add_argument("--schedule", action="store_true", help="Run in scheduled mode (every 24 hours)")
    args = parser.parse_args()

    # Run once immediately
    fetch_and_process_leads()
    
    # Bonus: Basic automation trigger (Scheduled run)
    if args.schedule:
        print("\nAutomation scheduled. Running every 24 hours. Press Ctrl+C to exit.")
        # Schedule the job to run every day
        schedule.every(24).hours.do(job)
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60) # wait one minute
        except KeyboardInterrupt:
            print("\nScheduled automation stopped.")
