import pandas as pd

def clean_zomato(input_path, output_path):
    print("Zomato cleaning started...")

    zomato = pd.read_csv(input_path)

    # select columns
    zomato = zomato[[
        "location", "votes", "rate",
        "approx_cost(for two people)",
        "cuisines", "rest_type",
        "online_order", "listed_in(type)"
    ]]

    # rename
    zomato = zomato.rename(columns={
        "approx_cost(for two people)": "cost_for_2",
        "rate": "rating"
    })

    # rating clean
    zomato["rating"] = zomato["rating"].str.replace("/5", "", regex=False)
    zomato["rating"] = pd.to_numeric(zomato["rating"], errors="coerce")

    # votes clean
    zomato["votes"] = pd.to_numeric(zomato["votes"], errors="coerce")

    # cost clean
    zomato["cost_for_2"] = zomato["cost_for_2"].astype(str).str.replace(",", "")
    zomato["cost_for_2"] = pd.to_numeric(zomato["cost_for_2"], errors="coerce")

    # location clean
    zomato["location"] = zomato["location"].str.lower().str.strip()

    # cuisines explode
    zomato["cuisines"] = zomato["cuisines"].str.split(",")
    zomato = zomato.explode("cuisines")
    zomato["cuisines"] = zomato["cuisines"].str.strip().str.lower()

    # drop nulls
    zomato = zomato.dropna(subset=["location", "cuisines"])

    # rating fill
    location_avg = zomato.groupby("location")["rating"].transform("mean")
    zomato["rating"] = zomato["rating"].fillna(location_avg)
    zomato["rating"] = zomato["rating"].fillna(zomato["rating"].mean())

    # cost fill
    location_cost_avg = zomato.groupby("location")["cost_for_2"].transform("mean")
    zomato["cost_for_2"] = zomato["cost_for_2"].fillna(location_cost_avg)

    # rest type clean
    zomato["rest_type"] = zomato["rest_type"].str.lower().str.strip()
    zomato = zomato.dropna(subset=["rest_type"])

    # filters
    zomato = zomato[(zomato["rating"] >= 1) & (zomato["rating"] <= 5)]
    zomato = zomato[zomato["cost_for_2"] < 5000]

    # cost per person
    zomato["cost_per_person"] = zomato["cost_for_2"] / 2
    zomato.drop("cost_for_2", axis=1, inplace=True)

    # location standardization
    zomato["location"] = zomato["location"].str.replace(r"\d+(st|nd|rd|th)\s*block", "", regex=True)
    zomato["location"] = zomato["location"].str.replace("block", "")
    zomato["location"] = zomato["location"].str.strip()

    # save
    zomato.to_csv(output_path, index=False)

    print("Zomato cleaning completed. File saved!")


if __name__ == "__main__":
    clean_zomato(
        input_path="data/raw/zomato.csv",
        output_path="data/processed/zomato_clean.csv"
    )