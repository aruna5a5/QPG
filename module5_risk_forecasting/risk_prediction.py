
def calculate_risk(
    corrosion,
    embrittlement,
    toughness_loss
):
    # Illustrative normalized indicators.
    # Weights and scales require validation.
    risk = (
        0.30 * corrosion +
        0.40 * embrittlement +
        0.30 * toughness_loss
    )

    return max(0, min(100, risk))


score = calculate_risk(
    corrosion=70,
    embrittlement=85,
    toughness_loss=60
)

print("Pipeline risk score:", score)
