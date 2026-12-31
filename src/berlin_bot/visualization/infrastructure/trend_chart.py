import altair as alt
import pandas as pd


def make_trend_chart(trend_df: pd.DataFrame, year: int, noun: str, dark: bool) -> alt.Chart:
    """Places per year as a glowing line; the y axis starts near the data, not at 0, so the
    change is visible. The chosen starting year is marked."""
    base = alt.Chart(trend_df).encode(
        x=alt.X("Year:O", axis=alt.Axis(labelAngle=0, title=None)),
        y=alt.Y("Count:Q", scale=alt.Scale(zero=False, nice=True), title=noun),
        tooltip=["Year", "Count"],
    )
    gradient = alt.Gradient(
        gradient="linear",
        stops=[
            alt.GradientStop(color="rgba(255,46,136,0.45)", offset=0),
            alt.GradientStop(color="rgba(255,46,136,0.0)", offset=1),
        ],
        x1=1,
        x2=1,
        y1=0,
        y2=1,
    )
    area = base.mark_area(color=gradient, interpolate="monotone")
    line = base.mark_line(color="#ff2e88", strokeWidth=3, interpolate="monotone")
    points = base.mark_circle(size=70, color="#4cc9f0" if dark else "#0b8fbf", opacity=1)
    start = (
        alt.Chart(trend_df[trend_df["Year"] == year])
        .mark_rule(color="#ffd60a", strokeDash=[4, 4], strokeWidth=2)
        .encode(x="Year:O")
    )
    return (area + line + points + start).properties(height=360)
