1) Запустить в docker приложение https://github.com/anestesia001/cmdb-37/tree/main
   
 ```
services:
  postgresDB:
    image: postgres:18-alpine
    container_name: PostgresDB
    env_file: env.example
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql
      - ./db/init.sql:/docker-entrypoint-initdb.d/init.sql:ro
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $${POSTGRES_USER} -d $${POSTGRES_DB}"]
      interval: 5s
      timeout: 3s
      retries: 10
    restart: unless-stopped


  app:
    image: golang:1.24-alpine
    container_name: CMDB
    working_dir: /app
    env_file: env.example
    command: sh -c "go mod tidy && go run ."
    ports:
      - "8080:8080"
    volumes:
      - ./app/main.go:/app/main.go:ro
      - ./app/go.mod:/app/go.mod
      - ./app:/go/pkg/mod
      - gocache:/root/.cache/go-build
    depends_on:
      postgresDB:
        condition: service_healthy


volumes:
  pgdata:
  gomod:
  gocache:

```


![](https://github.com/matveyframe/Lesson_26/blob/main/task1_result.PNG "Logo Title Text 1")

2) Написать скрипт, который обращается к CMDB API и выводит:
<br> - список всех серверов;</br>
<br> - список серверов конкретного окружения (dev/prod/etc); </br>
<br> - список серверов в заданном через аргумент состоянии (runnung/stopped/maintenance); </br>

 ```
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

```

![](https://github.com/matveyframe/Lesson_26/blob/main/task2_result.PNG "Logo Title Text 1")

3) Написать скрипт, который обращается к CMDB API и добавляет или удаляет сервер

 ```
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
```

![](https://github.com/matveyframe/Lesson_26/blob/main/task3_result.PNG "Logo Title Text 1")






