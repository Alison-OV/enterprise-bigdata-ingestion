import sys
import time
from pipeline_bronze import BronzePipeline
from pipeline_silver import SilverPipeline
from pipeline_gold import GoldPipeline

def main():
    print(" ENTERPRISE BIG DATA PIPELINE ORCHESTRATOR - STARTING EXECUTION")
    
    start_time = time.time()
    
    try:
        # PHASE 1: Ingestion
        bronze = BronzePipeline()
        bronze.run()
        
        # PHASE 2: Integrity and Quality
        silver = SilverPipeline()
        silver.run()
        
        # PHASE 3: Kimball Modeling
        gold = GoldPipeline()
        gold.run()
        
        execution_time = round(time.time() - start_time, 4)
        print(f" SUCCESS: Pipeline completed successfully in {execution_time} seconds.")
        
    except Exception as e:
        print(f"\n PIPELINE CRITICAL FAILURE: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()