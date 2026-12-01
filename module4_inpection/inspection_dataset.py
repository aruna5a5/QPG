
import pandas as pd

data = {
    "segment": ["P001", "P002", "P003", "P004", "P005"],
    "risk": [95, 75, 40, 90, 30],
    "cost": [20, 15, 10, 25, 8]
}

df = pd.DataFrame(data)

df.to_csv(
    "inspection_data.csv",
    index=False
)
