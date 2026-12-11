import ast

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
def make_room_key_for_object_parsers(name):
    if pd.isna(name) or not isinstance(name, str):
        return name
    name_shortend=name.split(",", 1)[0]
    name_shortend=name_shortend.strip()
    if name_shortend[:5]=="Salle":
        return name_shortend[6:]
    return name_shortend
def parse_date_created_to_columns(s):
    if s.strip()=="[]":
        return ["","","inconnu"]
    cols = ["startYear", "endYear", "imprecision", "text", "type", "doubt"]
    d = ast.literal_eval(s)[0]
    return [
        d.get("startYear") or "",
        d.get("endYear") or "",
        d.get("text") or "",
    ]


def calculate_exhibition_status(exhibit):
    if pd.isna(exhibit) or not isinstance(exhibit, str):
        return "not exhibited"
    exhibit=exhibit.strip()
    if exhibit=="non exposé":
        return "not exhibited"
    parts = exhibit.split(",", 1)
    wing = parts[0].strip()
    if wing in("Denon","Sully","Richelieu"):
        return "exhibited at Louvre"
    return "exhibited away"

def parse_rooms(df):
    """
    The role of this function is to get a dictionary of rooms and their properties,
     out of df of collection objects.
    """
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
    df_exhibited["room_number"] = df_exhibited['room_number'].str.split("(", n=1).str[0].str.rstrip()
    df_exhibited["room_name"] = df_exhibited.iloc[:, 0].str.split("-", n=1).str[1].str.split(",", n=1).str[0].str.rstrip()
    df_exhibited["level"]=df_exhibited.iloc[:, 1].str.split(",", n=2).str[2].str[8:].str.rstrip()
    cols = ["room_number", "wing", "classification","room_name", "level"]
    df_exhibited.dropna(subset=cols, inplace=True)
    records = df_exhibited[cols].to_dict(orient="records")
    return {row["room_number"]: row for row in records}
def parse_departments(df):
    departments=df['collections']
    departments_unique=pd.unique(departments)
    return departments_unique
def parse_paintings(df):
    pt=df[df['collection']=='Département des Peintures']
    pt['room_key']=pt['room'].map(make_room_key_for_object_parsers)
    pt['type']='peinture'




# def parse_painting_techniques(pt):
#     techniques=pt['materialsAndTechniques']
#     techniques_unique=pd.unique(techniques)
#     techniques_dict={}
#     for technique in techniques_unique:
