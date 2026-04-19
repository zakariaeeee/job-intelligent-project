import pandas as pd

data = {
    "job_title": ["Data Engineer", "Data Analyst"],
    "company": ["Google", "Amazon"]
}

df = pd.DataFrame(data)
print(df)