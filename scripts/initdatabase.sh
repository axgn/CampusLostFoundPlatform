#!/usr/bin/env bash

set -e

check_env() {
    local name="$1"
    local value="${!name}"

    if [ -z "$value" ]; then
        echo "Error: Environment variable '$name' is not set."
        exit 1
    fi

    echo "$value"
}

CONTAINER_NAME=$(check_env CONTAINER_NAME)
ROOT_PASSWORD=$(check_env DB_PASSWORD)
DATABASE=$(check_env DB_NAME)
PORT=$(check_env DB_PORT)

docker rm -f "$CONTAINER_NAME" >/dev/null 2>&1 || true

docker run -d \
    --name "$CONTAINER_NAME" \
    -e MYSQL_ROOT_PASSWORD="$ROOT_PASSWORD" \
    -e MYSQL_DATABASE="$DATABASE" \
    -p "$PORT:3306" \
    mysql:8.4
