function Check-Env {
    param (
        [string]$Name
    )

    $value = [Environment]::GetEnvironmentVariable($Name)

    if ([string]::IsNullOrWhiteSpace($value)) {
        Write-Host "Error: Environment variable '$Name' is not set."
        exit 1
    }

    return $value
}

$ContainerName = Check-Env "CONTAINER_NAME"
$RootPassword = Check-Env "DB_PASSWORD"
$Database = Check-Env "DB_NAME"
$Port = Check-Env "DB_PORT"


docker rm -f $ContainerName 2>$null

docker run -d `
    --name $ContainerName `
    -e MYSQL_ROOT_PASSWORD=$RootPassword `
    -e MYSQL_DATABASE=$Database `
    -p ${Port}:3306 `
    mysql:8.4
