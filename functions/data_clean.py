#  This is the lead for the data cleaning


import pandas as pd
import numpy as np
import astropy.time as ap



# clean and sort data
def clean_data():
    df = pd.read_csv("data/star_classification.csv")
    
    df = df.drop_duplicates()
    
    df = df[df["u"].between(0, 50) & df["g"].between(0, 50) & df["r"].between(0, 50) & df["i"].between(0, 50)]
    
    cols = ["obj_ID", "u", "g", "r", "i", "z", "MJD"]
    
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
        
    df = df.sort_values(["MJD", "obj_ID"], ascending=[True, True])
    
    
    df["date"] = ap.Time(df["MJD"], format="mjd").to_datetime()
    
    df["g_r"] = df["g"] - df["r"] # baseline for visible star colors

    star = df["class"] == "STAR"
    
    df["star_color"] = "N/A"
    df.loc[star, "star_color"] = pd.cut(
        df.loc[star, "g_r"],
        bins=[-np.inf, -0.25, -0.1, 0.2, 0.4, 0.7, 1.3, np.inf],
        labels=["blue", "blue-white", "white", "white-yellow", "yellow", "orange", "red"],
        right=False,
    ).astype(str)
        

    df.to_csv(r"data/cleaned_data.csv", index=False)



if __name__ == "__main__":
    clean_data()