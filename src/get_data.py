import os
import requests
import xml.etree.ElementTree as ET
# create folders for data/raw
if not os.path.exists("data"):
    os.mkdir("data")
if not os.path.exists("data/raw"):
    os.mkdir("data/raw")

# Request XML data
url = ("https://sdmx.oecd.org/public/rest/data/OECD.EDU.IMEP,DSD_EAG_UOE_NON_FIN_STUD@DF_UOE_NF_SHARE_FIELD,/.ISCED11_5T8.GRAD...F00+F01+F02+F03+F04+F05+F06+F07+F08+F09+F10+_T..A...._T..F+M.?startPeriod=2023&endPeriod=2023&dimensionAtObservation=AllDimensions")
response = requests.get(url)
xml_path = "data/raw/oecd_2023_raw.xml"
with open(xml_path,"wb") as f:
    f.write(response.content)
    