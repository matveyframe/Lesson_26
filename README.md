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


![]( "Logo Title Text 1")

2) Написать скрипт, который обращается к CMDB API и выводит:
<br> - список всех серверов;</br>
<br> - список серверов конкретного окружения (dev/prod/etc); </br>
<br> - список серверов в заданном через аргумент состоянии (runnung/stopped/maintenance); </br>

 ```

```

![]( "Logo Title Text 1")

3) Написать скрипт, который обращается к CMDB API и добавляет или удаляет сервер

 ```

```

![]( "Logo Title Text 1")






