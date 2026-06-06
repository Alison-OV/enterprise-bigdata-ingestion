import os
import glob
import xml.etree.ElementTree as ET
import pandas as pd

class SilverPipeline:
    def __init__(self, input_dir="./lakehouse/bronze", output_dir="./lakehouse/silver"):
        self.input_dir = input_dir
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def run(self):
        print("\n [SILVER] Initiating the Cleaning and Structural Transformation Process...")
        search_path = os.path.join(self.input_dir, "*.xml")
        xml_files = glob.glob(search_path)
        
        parsed_records = []
        
        for file in xml_files:
            tree = ET.parse(file)
            root = tree.getroot()
            
            for tx in root.findall(".//Transaction"):
                record = {
                    "transaction_id": tx.get("id"),
                    "store_name": tx.find("StoreName").text,
                    "total_amount": float(tx.find("TotalAmount").text),
                    "transaction_date": pd.to_datetime(tx.find("TransactionDate").text),
                    "customer_id": tx.find("CustomerID").text
                }
                parsed_records.append(record)
        
        df = pd.DataFrame(parsed_records)
        
        df.drop_duplicates(subset=["transaction_id"], keep="first", inplace=True)
        df["total_amount"] = df["total_amount"].fillna(0.0)
        
        output_file = os.path.join(self.output_dir, "cleansed_transactions.json")
        df.to_json(output_file, orient="records", date_format="iso", indent=4)
        print(f" Successfully generated normalized Silver layer in: {output_file}")
        print("[SILVER SUCCEEDED]")