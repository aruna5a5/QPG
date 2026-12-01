
import pandas as pd

data = {
    "segment_id": ["P001", "P002", "P003", "P004"],
    "material": ["X65", "X65", "X70", "X70"],
    "pressure": [50, 55, 60, 52],
    "temperature": [35, 40, 45, 38],
    "hydrogen": [5, 10, 15, 8]
}

df = pd.DataFrame(data)

df.to_csv(
    "pipeline_segments.csv",
    index=False
)

print(df)
