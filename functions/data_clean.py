#  This is the lead for the data cleaning


import pandas as pd
import numpy as np
import astropy.time as ap



# clean and sort data
def clean_data():
    df = pd.read_csv("data/star_classification.csv")
    
    df = df.drop_duplicates()
    df = df.dropna()
    df = df[df["u"].between(0, 50) & df["g"].between(0, 50) & df["r"].between(0, 50) & df["i"].between(0, 50)]
    
    cols = ["obj_ID", "u", "g", "r", "i", "z", "MJD"]
    
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
        
    df = df.sort_values(["MJD", "obj_ID"], ascending=[True, True])
    
    
    df["date"] = ap.Time(df["MJD"], format="mjd").to_datetime()
    
    df["g_r"] = df["g"] - df["r"] # baseline for visible star colors
    df["u_g"] = df["u"] - df["g"] # best for distingushing hot stars 
    df["r_i"] = df["r"] - df["i"] # part 1 for cool orange and red stars
    df["i_z"] = df["i"] - df["z"] # part 2
    
    # Orange/Red or Blue/White/Yellow
    df["is_OR"] = df["g_r"] > 0.7
    df["is_BWY"] = df["g_r"] <= 0.7
    
    # orange or red
    df["is_orange"] = (df["g_r"] > 0.7) & (df["g_r"] <= 1.3)
    df["is_red"] = df["g_r"] > 1.3
    
    # blue or white or yellow
    df["is_blue"] = df["g_r"] < -0.25
    df["is_bw"] = (df["g_r"] >= -0.25) & (df["g_r"] < -0.1)
    df["is_white"] = (df["g_r"] >= -0.1) & (df["g_r"] < 0.2)
    df["is_wy"] = (df["g_r"] >= 0.2) & (df["g_r"] < 0.4)
    df["is_yellow"] = (df["g_r"] >= 0.4) & (df["g_r"] < 0.7)
        

    df.to_csv(r"data/cleaned_data.csv", index=False)



if __name__ == "__main__":
    clean_data()