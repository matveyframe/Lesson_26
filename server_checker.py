import requests

url = "http://localhost:8080/api/servers"

print("1 - All servers")
print("2 - servers for a specific environment (dev/stage/prod)")
print("3 - servers in the state specified via an argument (running/stopped/maintenance)")
choice = input("Option: ")

params = {}
if choice == "2":
    params["env"] = input("Environment: ")
elif choice == "3":
    params["status"] = input("State: ")

response = requests.get(url, params=params)
servers = response.json()

for s in servers:
    print(s["id"], s["hostname"], s["ip_address"], s["environment"], s["status"])