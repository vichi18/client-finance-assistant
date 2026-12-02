import requests


def get_exchange_rate(base="EUR", target="CHF"):
    url = f"https://api.frankfurter.app/latest?from={base}&to={target}"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    return data["rates"][target]


if __name__ == "__main__":
    rate = get_exchange_rate()
    print(f"EUR/CHF: {rate}")