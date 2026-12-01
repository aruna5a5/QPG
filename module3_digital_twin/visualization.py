
import pandas as pd
import plotly.express as px

df = pd.read_csv("updated_pipeline.csv")

fig = px.bar(
    df,
    x="segment_id",
    y="pressure",
    color="hydrogen",
    title="Pipeline Segment Monitoring"
)

fig.show()
