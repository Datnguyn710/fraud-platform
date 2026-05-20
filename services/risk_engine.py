def calculate_risk(
    amount,
    location,
    device
):

    score = 0

    if amount > 10000:
        score += 40

    if location.lower() != "vietnam":
        score += 30

    trusted_devices = [
        "chrome",
        "firefox",
        "edge"
    ]

    if device.lower() not in trusted_devices:
        score += 20

    return score