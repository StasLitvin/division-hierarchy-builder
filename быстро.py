import pandas as pd
import numpy as np
from collections import defaultdict

file_path = "Microsoft Excel Worksheet.xlsx"
df_raw = pd.read_excel(file_path)

df_raw = df_raw.dropna(subset=["DivisionId"])

df_raw["DivisionId"] = df_raw["DivisionId"].astype(str)
df_raw["HigherDivisionId"] = df_raw["HigherDivisionId"].astype(str).replace("nan", np.nan)

divisions_unique = df_raw.drop_duplicates(subset=["DivisionId"])[["DivisionId", "Name", "HigherDivisionId"]].copy()

id_to_name = dict(zip(divisions_unique["DivisionId"], divisions_unique["Name"]))

children = defaultdict(list)
for _, row in divisions_unique.iterrows():
    child_id = row["DivisionId"]
    parent_id = row["HigherDivisionId"]
    if pd.notna(parent_id):
        children[parent_id].append(child_id)

all_ids = set(id_to_name.keys())
parents = set(children.keys())
roots = all_ids - parents

def traverse(node, level=0, path=""):
    node_name = id_to_name[node]
    current_path = f"{path}/{node_name}" if path else node_name
    result = [(node, node_name, level, current_path)]
    for child in children[node]:
        result.extend(traverse(child, level + 1, current_path))
    return result

hierarchy = []
for root in roots:
    hierarchy.extend(traverse(root))

df_hierarchy = pd.DataFrame(hierarchy, columns=["DivisionId", "DivisionName", "Level", "Path"])

grouped = df_raw.groupby("DivisionId").agg({
    "Position": lambda x: list(set(x)),
    "Rate": "sum",
    "Name-2": lambda x: list(set(x))
}).reset_index().rename(columns={
    "Position": "Positions",
    "Rate": "TotalRate",
    "Name-2": "People"
})

df_result = pd.merge(df_hierarchy, grouped, on="DivisionId", how="left")

df_result["Positions"] = df_result["Positions"].apply(lambda x: x if isinstance(x, list) else [])
df_result["People"] = df_result["People"].apply(lambda x: x if isinstance(x, list) else [])
df_result["TotalRate"] = df_result["TotalRate"].fillna(0)

parent_map = dict(zip(divisions_unique["DivisionId"], divisions_unique["HigherDivisionId"]))
df_result["HigherDivisionId"] = df_result["DivisionId"].map(parent_map)

df_result = df_result[[
    "DivisionId", "DivisionName", "HigherDivisionId", "Level", "Path",
    "TotalRate", "Positions", "People"
]]

df_result.sort_values(["Level", "Path"], inplace=True)

output_file = "division_hierarchy.xlsx"
df_result.to_excel(output_file, index=False)
print(f"Готово! Результат сохранён в {output_file}")

print(df_result.head(10).to_string())
