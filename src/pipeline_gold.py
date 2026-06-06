import os
import pandas as pd
import hashlib

class GoldPipeline:
    def __init__(self, input_dir="./lakehouse/silver", output_dir="./lakehouse/gold"):
        self.input_dir = input_dir
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _generate_surrogate_key(self, string_id):
        return hashlib.md5(str(string_id).encode()).hexdigest()[:10]

    def run(self):
        print("\n [GOLD] Generating Data Warehouse under the Kimball Model (Fact & Dim)...")
        input_file = os.path.join(self.input_dir, "cleansed_transactions.json")
        
        if not os.path.exists(input_file):
            raise FileNotFoundError("No se encontraron los datos limpios en Silver.")
            
        df_silver = pd.read_json(input_file)
        
        dim_customer = df_silver[["customer_id"]].drop_duplicates().copy()
        dim_customer["customer_sk"] = dim_customer["customer_id"].apply(self._generate_surrogate_key)
        dim_customer["customer_segment"] = "PREMIUM_RETAIL" 
        
        dim_store = df_silver[["store_name"]].drop_duplicates().copy()
        dim_store["store_sk"] = dim_store["store_name"].apply(self._generate_surrogate_key)
        dim_store["region"] = dim_store["store_name"].apply(lambda x: "Norte" if "San_Pedro" in x else "Centro")
        
        fact_sales = df_silver.copy()
        fact_sales["customer_sk"] = fact_sales["customer_id"].apply(self._generate_surrogate_key)
        fact_sales["store_sk"] = fact_sales["store_name"].apply(self._generate_surrogate_key)
        
        fact_sales = fact_sales[["transaction_id", "customer_sk", "store_sk", "transaction_date", "total_amount"]]
        
        dim_customer.to_json(os.path.join(self.output_dir, "dim_customer.json"), orient="records", indent=4)
        dim_store.to_json(os.path.join(self.output_dir, "dim_store.json"), orient="records", indent=4)
        fact_sales.to_json(os.path.join(self.output_dir, "fact_sales.json"), orient="records", indent=4)
        
        print(f"✔ Data Warehouse Successfully Generated in {self.output_dir}:")
        print("   -> FACT_SALES (Transactional Metrics)")
        print("   -> DIM_CUSTOMER (Customer Metadata)")
        print("   -> DIM_STORE (Geographic Store Hierarchy)")
        print("✅ [GOLD SUCCEEDED] Lakehouse operational")