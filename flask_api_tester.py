import requests


new_wifi_entry_url = f"http://127.0.0.1:5000/new-entry?name=&password="
get_all_wifis_url = " http://127.0.0.1:5000/get-wifis"
wifis_response = requests.get(get_all_wifis_url)
print(wifis_response)