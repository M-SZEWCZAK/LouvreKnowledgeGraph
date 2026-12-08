import pandas as pd
import numpy as np
def strip_room_name(name):
    #name should not have any spaces at beginning
    if pd.isna(name) or not isinstance(name, str):
        return name
    if name[:5]=="Salle":
        return name[6:]
    else:
        return name
def parse_rooms(df):
    df_exhibited=df[df['room']!='']
    df_exhibited = (
        df_exhibited[['currentLocation', 'room']]
        .drop_duplicates()
        .reset_index(drop=True)
    )
    df_exhibited["wing"] = df_exhibited.iloc[:, 0].str.split(",", n=1).str[0].str.rstrip()
    df_exhibited["classification"]=df_exhibited.iloc[:, 0].str.split("[", n=1).str[1].str.split("]", n=1).str[0].str.rstrip()
    df_exhibited["room_number_prep"] = df_exhibited.iloc[:, 0].str.split("]", n=1).str[1].str.split("-", n=1).str[0].str.lstrip()
    df_exhibited["room_number"] = df_exhibited["room_number_prep"].map(strip_room_name).str.rstrip()
    df_exhibited["room_name"] = df_exhibited.iloc[:, 0].str.split("-", n=1).str[1].str.split(",", n=1).str[0].str.rstrip()
    df_exhibited["level"]=df_exhibited.iloc[:, 1].str.split(",", n=2).str[2].str[8:].str.rstrip()
    cols = ["room_number", "wing", "classification","room_name", "level"]
    df_exhibited.dropna(subset=cols, inplace=True)
    records = df_exhibited[cols].to_dict(orient="records")
    return {row["room_number"]: row for row in records}
