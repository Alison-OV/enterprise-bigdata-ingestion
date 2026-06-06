import os
import xml.etree.ElementTree as ET

class BronzePipeline:
    def __init__(self, output_dir="./lakehouse/bronze"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def _simulate_api_xml_response(self, page):
        if page > 2: 
            return None
            
        root = ET.Element("APIResponse", page=str(page), next_page=str(page+1) if page < 2 else "NULL")
        transactions = ET.SubElement(root, "Transactions")
        
        data = [
            # PAGE 1
            {"id": "T10011", "store": "Tegucigalpa_Centenario", "total": "1550.50", "date": "2026-06-01", "customer": "C701"},
            {"id": "T10012", "store": "San_Pedro_Sula_Circunvalacion", "total": "420.00", "date": "2026-06-02", "customer": "C702"},
            {"id": "T10013", "store": "La_Ceiba_Centro", "total": "870.25", "date": "2026-06-03", "customer": "C703"},
            {"id": "T10014", "store": "Choluteca_Plaza", "total": "2350.75", "date": "2026-06-04", "customer": "C704"},
            {"id": "T10015", "store": "Comayagua_Mall", "total": "620.00", "date": "2026-06-05", "customer": "C705"},
            {"id": "T10016", "store": "Danli_Centro", "total": "315.50", "date": "2026-06-06", "customer": "C706"},
            {"id": "T10017", "store": "Juticalpa_Principal", "total": "1450.00", "date": "2026-06-07", "customer": "C707"},
            {"id": "T10018", "store": "El_Progreso_Norte", "total": "720.80", "date": "2026-06-08", "customer": "C708"},
            {"id": "T10019", "store": "Tela_Boulevard", "total": "1120.00", "date": "2026-06-09", "customer": "C709"},
            {"id": "T100110", "store": "Tegucigalpa_Centenario", "total": "980.25", "date": "2026-06-10", "customer": "C710"},

            # PAGE 2
            {"id": "T10021", "store": "Tegucigalpa_Centenario", "total": "1800.00", "date": "2026-06-11", "customer": "C711"},
            {"id": "T10022", "store": "San_Pedro_Sula_Circunvalacion", "total": "950.00", "date": "2026-06-12", "customer": "C712"},
            {"id": "T10023", "store": "La_Ceiba_Centro", "total": "450.75", "date": "2026-06-13", "customer": "C713"},
            {"id": "T10024", "store": "Choluteca_Plaza", "total": "720.15", "date": "2026-06-14", "customer": "C714"},
            {"id": "T10025", "store": "Comayagua_Mall", "total": "1300.40", "date": "2026-06-15", "customer": "C715"},
            {"id": "T10026", "store": "Danli_Centro", "total": "500.00", "date": "2026-06-16", "customer": "C716"},
            {"id": "T10027", "store": "Juticalpa_Principal", "total": "2870.00", "date": "2026-06-17", "customer": "C717"},
            {"id": "T10028", "store": "El_Progreso_Norte", "total": "660.90", "date": "2026-06-18", "customer": "C718"},
            {"id": "T10029", "store": "Tela_Boulevard", "total": "1500.00", "date": "2026-06-19", "customer": "C719"},
            {"id": "T100210", "store": "Tegucigalpa_Centenario", "total": "230.50", "date": "2026-06-20", "customer": "C720"},

            # PAGE 3
            {"id": "T10031", "store": "Tegucigalpa_Centenario", "total": "2100.75", "date": "2026-06-21", "customer": "C721"},
            {"id": "T10032", "store": "San_Pedro_Sula_Circunvalacion", "total": "890.00", "date": "2026-06-22", "customer": "C722"},
            {"id": "T10033", "store": "La_Ceiba_Centro", "total": "1250.30", "date": "2026-06-23", "customer": "C723"},
            {"id": "T10034", "store": "Choluteca_Plaza", "total": "340.20", "date": "2026-06-24", "customer": "C724"},
            {"id": "T10035", "store": "Comayagua_Mall", "total": "1670.00", "date": "2026-06-25", "customer": "C725"},
            {"id": "T10036", "store": "Danli_Centro", "total": "720.40", "date": "2026-06-26", "customer": "C726"},
            {"id": "T10037", "store": "Juticalpa_Principal", "total": "980.00", "date": "2026-06-27", "customer": "C727"},
            {"id": "T10038", "store": "El_Progreso_Norte", "total": "550.75", "date": "2026-06-28", "customer": "C728"},
            {"id": "T10039", "store": "Tela_Boulevard", "total": "1890.25", "date": "2026-06-29", "customer": "C729"},
            {"id": "T100310", "store": "Tegucigalpa_Centenario", "total": "430.00", "date": "2026-06-30", "customer": "C730"}
        ]
        
        for item in data:
            tx = ET.SubElement(transactions, "Transaction", id=item["id"])
            ET.SubElement(tx, "StoreName").text = item["store"]
            ET.SubElement(tx, "TotalAmount").text = item["total"]
            ET.SubElement(tx, "TransactionDate").text = item["date"]
            ET.SubElement(tx, "CustomerID").text = item["customer"]
            
        return ET.tostring(root, encoding="utf-8")

    def run(self):
        print("\n🥉 [BRONZE] Init Ingestion of API (XML)...")
        page = 1
        while True:
            xml_data = self._simulate_api_xml_response(page)
            if xml_data is None:
                break
                
            file_path = os.path.join(self.output_dir, f"raw_transactions_page_{page}.xml")
            with open(file_path, "wb") as f:
                f.write(xml_data)
                
            print(f"✔ Raw data ingested in bronze: {file_path}")
            
            root = ET.fromstring(xml_data)
            next_page = root.get("next_page")
            if next_page == "NULL":
                break
            page = int(next_page)
            
        print("✅ [BRONZE SUCCEEDED] ALL DATA COMPLETED.")