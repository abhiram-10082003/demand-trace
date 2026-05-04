import os

# import functions from scripts
from scripts.zomato_cleaning import clean_zomato
from scripts.swiggy_cleaning import clean_swiggy


def create_folders():
    print("Checking folder structure...")

    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    print("Folder structure ready.\n")


def run_pipeline():
    print("🚀 Pipeline started...\n")

    # Step 1: Zomato Cleaning
    clean_zomato(
        input_path="data/raw/zomato.csv",
        output_path="data/processed/zomato_clean.csv"
    )

    print("-" * 50)

    # Step 2: Swiggy Cleaning
    clean_swiggy(
        input_path="data/raw/swiggy.csv",
        output_path="data/processed/swiggy_clean.csv"
    )

    print("\n✅ Pipeline completed successfully!")


if __name__ == "__main__":
    create_folders()
    run_pipeline()