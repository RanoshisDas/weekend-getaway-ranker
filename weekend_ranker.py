import pandas as pd

# Weights
PROXIMITY_WEIGHT = 0.40
RATING_WEIGHT = 0.35
POPULARITY_WEIGHT = 0.25

TOP_N = 5

# Proximity Scoring (based on state,city,zone)
def compute_proximity_score(source_row, destinations):

    score = pd.Series(0.0, index=destinations.index)

    # Same city 
    score[destinations["City"] == source_row["City"]] = 1.0

    # Same state 
    score[
        (destinations["State"] == source_row["State"])
        & (destinations["City"] != source_row["City"])
    ] = 0.8

    # Same zone 
    score[
        (destinations["Zone"] == source_row["Zone"])
        & (destinations["State"] != source_row["State"])
    ] = 0.6

    return score

# Ranking Function
def rank_weekend_destinations(source_city: str, df: pd.DataFrame) -> pd.DataFrame:

    source = df[df["City"].str.lower() == source_city.lower()]

    if source.empty:
       return pd.DataFrame()

    source_row = source.iloc[0]

    destinations = df[df["City"].str.lower() != source_city.lower()].copy()

    # Proximity score
    destinations["proximity_score"] = compute_proximity_score(
        source_row, destinations
    )

    # Remove far destinations (different zones)
    destinations = destinations[destinations["proximity_score"] > 0]

    if destinations.empty:
        return pd.DataFrame()

    # Normalize rating (out of 5)
    destinations["rating_score"] = destinations["Google review rating"] / 5.0

    # Normalize popularity
    max_popularity = destinations["Number of google review in lakhs"].max()
    destinations["popularity_score"] = (
        destinations["Number of google review in lakhs"] / max_popularity
    )

    # Final weighted score
    destinations["final_score"] = (
        PROXIMITY_WEIGHT * destinations["proximity_score"]
        + RATING_WEIGHT * destinations["rating_score"]
        + POPULARITY_WEIGHT * destinations["popularity_score"]
    )

    ranked = (
        destinations.sort_values("final_score", ascending=False)
        .head(TOP_N)
        .reset_index(drop=True)
    )

    return ranked[
        [
            "Name",
            "City",
            "State",
            "Zone",
            "Type",
            "Significance",
            "Weekly Off",
            "Google review rating",
            "Number of google review in lakhs",
            "Best Time to visit",
            "final_score",
        ]
    ]

# Printing with Color & Style
def print_weekend_destinations(df: pd.DataFrame, source_city: str) -> None:

    if df.empty:
        print(f"\033[31mNo weekend destinations found for \033[1;4m{source_city}\033[0;31m. Enter nearby city name.\033[0m")
        return

    for idx, row in df.iterrows():
        print(f"\033[1;32mNo {idx + 1} weekend destination for \033[34m{source_city}\033[0m")
        print(f"Name: \033[1;36m{row['Name']}\033[0m")
        print(f"City: {row['City']}")
        print(f"State: {row['State']}")
        print(f"Zone: {row['Zone']}")
        print(f"Type: {row['Type']}")
        print(f"Significance: {row['Significance']}")
        print(f"\033[31mClosed to visitors: \033[1m{row['Weekly Off']}\033[0m")
        print(f"Best Time to Visit: {row['Best Time to visit']}")
        print(f"Google Review Rating: {row['Google review rating']}")
        print(
            f"Number of Google Reviews (lakhs): "
            f"{row['Number of google review in lakhs']}"
        )
        print(f"Recommendation Score: {row['final_score']:.2f}")
        print("\033[33;43m-" * 45,"\033[0m")


# Main Function
def main():
    df = pd.read_csv("travel_data.csv")

    source_cities = ["Delhi", "Mumbai", "Bengaluru","Kolkata","Balurghat"]

    for city in source_cities:
        print(f"\n\033[1;32mTop Weekend Destinations from \033[34m{city}")
        print("\033[0;33;41m-" * 60,"\033[0m")

        result = rank_weekend_destinations(city, df)
        print_weekend_destinations(result,city)


if __name__ == "__main__":
    main()
