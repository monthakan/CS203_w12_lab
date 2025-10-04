import requests
import os

def convert_currency(amount: float, from_currency: str, to_currency: str):
    """
    Convert amount from one currency to another using exchangerate-api.com
    """
    api_key = os.getenv("EXCHANGERATE_API_KEY")
    if not api_key:
        return "❌ API key for currency conversion is missing."

    url = f"https://v6.exchangerate-api.com/v6/{api_key}/pair/{from_currency}/{to_currency}/{amount}"
    print(url)
    # print("Converting currency...")


    try:
        resp = requests.get(url, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        if data.get("result") == "success":
            converted = round(data['conversion_result'], 2)
            return f"{amount} {from_currency} = {converted} {to_currency}"
        else:
            return "❌ Currency conversion failed."
    except requests.RequestException as e:
        return f"❌ Error: {e}"
# print(convert_currency(100, "USD", "EUR"))
# print(convert_currency(1, "BTC", "USD"))