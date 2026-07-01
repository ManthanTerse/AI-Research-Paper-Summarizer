import requests

try:
    r = requests.get("https://router.huggingface.co", timeout=10)
    print("Status:", r.status_code)
except Exception as e:
    print(e)