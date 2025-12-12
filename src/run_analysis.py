import os
import pandas as pd
from scipy.stats import ttest_ind

#create folder for results
if not os.path.exists("results"):
    os.mkdir("results")

#load data
df = pd.read_csv("data/processed/oecd_2023_clean.csv")

#filter STEM fileds only
# STEM fields: F04-natural science, F05-math & statistics, F06-CS, F07-Engineering
stem_fields = ["F04","F05","F06","F07"]
df= df[df["EDUCATION_FIELD"].isin(stem_fields)]

# RQ1a. descriptive statistics. 
mean_by_sex = df.groupby("SEX")["VALUE"].mean()
print(f"\n1a.Mean graduation percentage by gender:{mean_by_sex}")
mean_by_sex.to_csv("results/mean_by_sex.csv")

# RQ1b.independent sample t-test (male vs female)
female_values = df[df["SEX"]=="F"]["VALUE"]
male_values = df[df["SEX"]=="M"]["VALUE"]
t_stat,p_val = ttest_ind(male_values,female_values, equal_var=False)

print(f"\n1b.Independent samples t-test (male vs female):")
print("t-statistic:",t_stat)
print("p-value:",p_val)
with open("results/t_test_results.txt","w") as f:
    f.write(f"T-statistic:{t_stat}\n")
    f.write(f"P-value:{p_val}\n")

# RQ2 Gender gaps by country in STEM
# Goal: Identify which countries have the largest male–female gap
pivot = df.pivot_table(
    index=["REF_AREA", "EDUCATION_FIELD"],
    columns="SEX",
    values="VALUE"
) # Create a pivot table showing gender percentages by country * field

pivot =pivot.dropna(subset=["F","M"]) #drop rows that do not have both male and female data
# compute gender gap: male - female
pivot["GENDER_GAP"] = pivot["M"]-pivot["F"]

pivot_reset = pivot.reset_index()
pivot_reset.to_csv("results/gaps_country_field.csv", index=False)

gap_by_country = (
    pivot["GENDER_GAP"].groupby(level="REF_AREA").mean().sort_values(ascending=False)
)

print("\n2. Average gender gap by country (sorted):")
print(gap_by_country)
gap_by_country.to_csv("results/gap_by_country.csv")

# RQ3: Gender gaps by STEM fields
gap_by_field = (
    pivot["GENDER_GAP"].groupby(level="EDUCATION_FIELD")
    .mean().sort_values(ascending=False)
)
print("\n3. Average gender gap by STEM field (M - F):")
print(gap_by_field)
gap_by_field.to_csv("results/gap_by_field.csv")

largest_gap_field = gap_by_field.idxmax()
largest_gap_value = gap_by_field.max()
print(f"\nSTEM field with the largest gender gap: {largest_gap_field}({largest_gap_value:.2f})")