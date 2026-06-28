import subprocess
import os

notebooks = [
    '01_data_understanding.ipynb',
    '02_data_cleaning.ipynb',
    '03_feature_engineering.ipynb',
    '04_eda.ipynb'
]

os.makedirs('notebooks', exist_ok=True)

for nb in notebooks:
    path = os.path.join('notebooks', nb)
    if os.path.exists(path):
        print(f"  {nb} already exists")
    else:
        print(f"  {nb} not found (create manually or generate)")

print("Notebook files are ready in notebooks/ directory.")
print("Run: jupyter notebook notebooks/")
