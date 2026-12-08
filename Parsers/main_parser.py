import pandas as pd
import numpy as np
import json
import os
from support_parsers import *
def main_json_parser(json_file_path,output_directory,filter_out_department=None):
    base_df = pd.read_json(json_file_path)
    base_df['collection'].str.strip()
    if filter_out_department is not None:
        base_df = base_df[~base_df.collection.isin(filter_out_department)]
    room_dct=parse_rooms(base_df)
    json.dump(room_dct,open(os.path.join(output_directory,"room_dct.json"),"w"))
