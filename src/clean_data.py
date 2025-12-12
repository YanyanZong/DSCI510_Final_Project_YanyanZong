import os
import xml.etree.ElementTree as ET
import pandas as pd
# Again, create data folders
if not os.path.exists("data"):
    os.mkdir("data")
if not os.path.exists("data/processed"):
    os.mkdir("data/processed")
xml_path = "data/raw/oecd_2023_raw.xml"
tree = ET.parse(xml_path)
root = tree.getroot()

# Find all <generic:Obs> elements using elementtree
obs_list = root.findall(".//{http://www.sdmx.org/resources/sdmxml/schemas/v2_1/data/generic}Obs")

rows = [] #extract data from obs into a list
for obs in obs_list:
    obs_key=obs.find(".//{*}ObsKey")
    if obs_key is None:
        continue # many observations have no data, skip them.
    row = {
        "TIME_PERIOD": None,
        "REF_AREA":None,
        "EDUCATION_FIELD": None,
        "SEX": None,
        "VALUE":None, 
    } #these are the areas we want to analyze later

    # Add values to the areas we are interested in
    for val in obs_key.findall(".//{*}Value"):
        val_id = val.get("id")
        val_value = val.get("value")
        
        if val_id == "TIME_PERIOD":
            row["TIME_PERIOD"]=val_value
        elif val_id == "REF_AREA":
            row["REF_AREA"] = val_value
        elif val_id == "EDUCATION_FIELD":
            row["EDUCATION_FIELD"] = val_value
        elif val_id == "SEX":
            row["SEX"] =val_value

# For each observation, there is a value (percentage) which is the most important value for our study
    obs_value_node = obs.find(".//{*}ObsValue")
    if obs_value_node is not None: 
        value_string = obs_value_node.get("value") #if this obs has the value, get the value. 
        try:
            row["VALUE"]=float(value_string)
        except:
            row["VALUE"]=None 

    else:
        row["VALUE"] = None
    # if there is the percentage value, we will keep the data, otherwise exclude
    if row["VALUE"] is not None:
        rows.append(row) 

# turn it into pandas dataframe
df = pd.DataFrame(rows)
output_save_path = "data/processed/oecd_2023_clean.csv"
df.to_csv(output_save_path,index=False)



 