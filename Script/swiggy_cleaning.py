import pandas as pd

def clean_swiggy(input_path, output_path):
    print("Swiggy cleaning started...")

    swiggy = pd.read_csv(input_path)

    # city filter
    swiggy["City"] = swiggy["City"].str.lower().str.strip()
    swiggy = swiggy[swiggy["City"].str.contains("bangalore", na=False)]

    # select columns
    swiggy = swiggy[[
        "Area", "Avg ratings", "Total ratings",
        "Delivery time", "Food type", "Price"
    ]]

    # rename
    swiggy.rename(columns={
        "Area": "location",
        "Avg ratings": "rating",
        "Total ratings": "votes",
        "Delivery time": "delivery_time",
        "Food type": "cuisines",
        "Price": "cost"
    }, inplace=True)

    swiggy.columns = swiggy.columns.str.strip()

    # clean location
    swiggy["location"] = swiggy["location"].str.lower().str.strip()

    # remove duplicates
    swiggy = swiggy.drop_duplicates().copy()

    # cuisines explode
    swiggy["cuisines"] = swiggy["cuisines"].astype(str).str.split(",")
    swiggy["cuisines"] = swiggy["cuisines"].apply(lambda x: [i.strip().lower() for i in x])
    swiggy = swiggy.explode("cuisines")

    # convert numeric
    swiggy["rating"] = pd.to_numeric(swiggy["rating"], errors="coerce")
    swiggy["votes"] = pd.to_numeric(swiggy["votes"], errors="coerce")
    swiggy["delivery_time"] = pd.to_numeric(swiggy["delivery_time"], errors="coerce")
    swiggy["cost"] = pd.to_numeric(swiggy["cost"], errors="coerce")

    # save
    swiggy.to_csv(output_path, index=False)

    print("Swiggy cleaning completed. File saved!")


if __name__ == "__main__":
    clean_swiggy(
        input_path="data/raw/swiggy.csv",
        output_path="data/processed/swiggy_clean.csv"
    )