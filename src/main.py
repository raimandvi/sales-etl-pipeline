from extract import read_sales_data
from transform import clean_data, aggregate_sales
from load import save_data

RAW_PATH = r"C:\Users\raimo\OneDrive\Desktop\ETL_project1\data\raw\sales.csv"
OUTPUT_PATH = r"C:\Users\raimo\OneDrive\Desktop\ETL_project1\data\processes\processed_sales.csv"

def run_pipeline():
    df = read_sales_data(RAW_PATH)
    clean_df = clean_data(df)
    final_df = aggregate_sales(clean_df)
    save_data(final_df, OUTPUT_PATH)

if __name__ == "__main__":
    run_pipeline()