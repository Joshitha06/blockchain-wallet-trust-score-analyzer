import requests

API_KEY = "Y6YZ4SBTYQK2FJK1FBDIP6KK1794TUWTM7"


def get_transactions(address):

    url = (
        f"https://api.etherscan.io/v2/api"
        f"?chainid=1"
        f"&module=account"
        f"&action=txlist"
        f"&address={address}"
        f"&startblock=0"
        f"&endblock=99999999"
        f"&sort=desc"
        f"&apikey={API_KEY}"
    )

    response = requests.get(url)

    data = response.json()

    print(data)

    if data.get("status") != "1":
        return []

    return data["result"]


def calculate_score(transactions):

    tx_count = len(transactions)

    unique_addresses = len(
        set(
            tx["to"]
            for tx in transactions
            if tx.get("to")
        )
    )

    activity_score = 0
    network_score = 0
    maturity_score = 0

    # Activity Score (40)

    if tx_count > 5000:
        activity_score = 40
    elif tx_count > 1000:
        activity_score = 30
    elif tx_count > 100:
        activity_score = 20
    else:
        activity_score = 10

    # Network Score (30)

    if unique_addresses > 1000:
        network_score = 30
    elif unique_addresses > 100:
        network_score = 20
    elif unique_addresses > 20:
        network_score = 10
    else:
        network_score = 5

    # Maturity Score (30)

    if tx_count > 5000:
        maturity_score = 30
    elif tx_count > 1000:
        maturity_score = 20
    else:
        maturity_score = 10

    final_score = (
        activity_score
        + network_score
        + maturity_score
    )

    return {
        "final_score": final_score,
        "activity_score": activity_score,
        "network_score": network_score,
        "maturity_score": maturity_score,
        "tx_count": tx_count,
        "unique_addresses": unique_addresses
    }