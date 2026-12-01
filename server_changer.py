import requests

url = "http://localhost:8080/api/servers"

action = input("Option: (add/delete): ")

if action == "add":
    server = {
        "hostname": input("hostname: "),
        "ip_address": input("ip: "),
        "os": input("os: "),
        "environment": input("environment (dev/stage/prod): "),
        "status": input("status (running/stopped/maintenance): "),
        "cpu": int(input("cpu: ")),
        "ram": int(input("ram (MB): ")),
        "group": input("team: "),
    }
    response = requests.post(url, json=server)
    print(response.status_code, response.text)

elif action == "delete":
    server_id = input("Server id: ")
    response = requests.delete(url + "/" + server_id)
    print(response.status_code, response.text)

else:
    print("Failed")