import os
import pandas as pd
import matplotlib.pyplot as plt
#load data and filter the STEM fields
df = pd.read_csv("data/processed/oecd_2023_clean.csv")
stem_fields = ["F04", "F05", "F06", "F07"]
df = df[df["EDUCATION_FIELD"].isin(stem_fields)]

# 1. Boxplot: male vs female STEM graduation %
female_values = df[df["SEX"]=="F"]["VALUE"]
male_values = df[df["SEX"]=="M"]["VALUE"]

plt.boxplot([female_values, male_values],labels=["Female","Male"])
plt.title("STEM Graduation Percentages by Gender")
plt.xlabel("Gender")
plt.ylabel("Graduation Percentage (%)")
plt.savefig("results/boxplot_gender.png")
plt.close()

# 2. Bar Chart by STEM fields
gap_by_field = pd.read_csv("results/gap_by_field.csv")
field_labels = {
    "F04": "Natural Sciences",
    "F05": "Mathematics & Statistics",
    "F06": "Computer Science",
    "F07": "Engineering"
}
gap_by_field["FIELD_NAME"] = gap_by_field["EDUCATION_FIELD"].map(field_labels)
plt.bar(gap_by_field["FIELD_NAME"], gap_by_field["GENDER_GAP"])
plt.title("Average Gender Gap by STEM Field (Male - Female)")
plt.xlabel("STEM Field")
plt.ylabel("Gender Gap in Graduation (%)")
plt.xticks(rotation=25)
plt.axhline(0, color="black", linewidth=1)
plt.tight_layout()
plt.savefig("results/bar_gap_by_field.png")
plt.close()

# 3. Bar Chart by Countries
gap_by_country = pd.read_csv("results/gap_by_country.csv")
gap_by_country = gap_by_country.sort_values("GENDER_GAP", ascending=False)
plt.bar(gap_by_country["REF_AREA"], gap_by_country["GENDER_GAP"])
plt.title("Average Gender Gap in STEM Graduation by Country (Male - Female)")
plt.xlabel("Country")
plt.ylabel("Gender Gap (percentage points)")
plt.axhline(0, linewidth=1)
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("results/bar_gap_by_country.png")
plt.close()

# 4. Heatmap - gender gap by country * STEM field
gaps = pd.read_csv("results/gaps_country_field.csv")
gaps["FIELD_NAME"] = gaps["EDUCATION_FIELD"].map(field_labels)
heatmap_data= gaps.pivot(
    index="REF_AREA",
    columns="FIELD_NAME",
    values="GENDER_GAP"
) #reshaping the table to heatmap appropriate form
plt.figure(figsize=(10,10))
im = plt.imshow(heatmap_data, aspect="auto") #make heat map based on the matrix
plt.title("Gender Gap in STEM Graduation by Country and Field (Male - Female)")
plt.xlabel("STEM Field")
plt.ylabel("Country")

#add labels to the heatmap
plt.xticks(range(len(heatmap_data.columns)),heatmap_data.columns,rotation=30,ha="right")
plt.yticks(range(len(heatmap_data.index)),heatmap_data.index, fontsize=8)
plt.subplots_adjust(left=0.25, bottom=0.15)
cbar = plt.colorbar(im)
cbar.set_label("Gender Gap (%, M - F)")
plt.tight_layout()
plt.savefig("results/heatmap_country_field.png")
plt.close()