import pandas as pd

def calculate_score(row, profession):
    score = 0

    # STUDENT
    if profession == "Student":
        if "RTX" in row["GPU"]:
            score += 3
        if row["RAM"] >= 16:
            score += 2
        if "i7" in row["Processor"]:
            score += 2
        if row["Weight"] > 2:
            score -= 1

    # TEACHER
    elif profession == "Teacher":
        if row["Weight"] < 1.8:
            score += 3
        if row["GPU"] == "Integrated":
            score += 2
        if row["Display"] == 15.6:
            score += 1

    # OFFICE
    elif profession == "Office Worker":
        if row["Weight"] < 1.8:
            score += 2
        if row["RAM"] >= 16:
            score += 2
        if row["GPU"] == "Integrated":
            score += 1

    return score


def recommend_laptops(budget, profession):
    df = pd.read_csv("laptops.csv")

    # Filter by budget
    df = df[df["Price"] <= budget]

    # Apply scoring
    df["Score"] = df.apply(lambda row: calculate_score(row, profession), axis=1)

    # Sort by score
    df = df.sort_values(by="Score", ascending=False)

    return df.head(3)