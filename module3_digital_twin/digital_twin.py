
import pandas as pd

df = pd.read_csv("pipeline_segments.csv")

def update_pipeline(segment_id, pressure,
                    temperature, hydrogen):

    global df

    df.loc[
        df["segment_id"] == segment_id,
        ["pressure", "temperature", "hydrogen"]
    ] = [pressure, temperature, hydrogen]

    return df

updated = update_pipeline(
    "P001", 55, 40, 10
)

print(updated)

updated.to_csv(
    "updated_pipeline.csv",
    index=False
)
