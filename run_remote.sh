#!/bin/bash
set -e

# Configuration
SERVER_PORT=5051
BASE_DIR="/data/d_patent_yxs_backend"
ZIP_FILE="/root/project.zip"
JAR_NAME="patent-search-0.0.1-SNAPSHOT.jar"

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

echo "Checking dependencies..."
# Install Java, Maven, Unzip
if [ -f /etc/redhat-release ]; then
    if ! command_exists java; then sudo yum install -y java-1.8.0-openjdk-devel; fi
    if ! command_exists mvn; then sudo yum install -y maven; fi
    if ! command_exists unzip; then sudo yum install -y unzip; fi
    if ! command_exists netstat; then sudo yum install -y net-tools; fi
elif [ -f /etc/debian_version ]; then
    sudo apt-get update
    if ! command_exists java; then sudo apt-get install -y openjdk-8-jdk; fi
    if ! command_exists mvn; then sudo apt-get install -y maven; fi
    if ! command_exists unzip; then sudo apt-get install -y unzip; fi
    if ! command_exists netstat; then sudo apt-get install -y net-tools; fi
fi

echo "Deploying code..."
mkdir -p "$BASE_DIR"
# Clean old files but keep logs if needed? No, clean all for fresh deploy.
rm -rf "$BASE_DIR"/*

echo "Unzipping..."
unzip -o "$ZIP_FILE" -d "$BASE_DIR"

echo "Building..."
cd "$BASE_DIR"
mvn clean package -DskipTests

# Find Available Port
check_port() {
    if command_exists netstat; then
        netstat -tuln | grep ":$1 " > /dev/null
    elif command_exists ss; then
        ss -tuln | grep ":$1 " > /dev/null
    else
        return 1
    fi
}

echo "Checking port availability..."
while check_port $SERVER_PORT; do
    echo "Port $SERVER_PORT is in use. Trying next port..."
    SERVER_PORT=$((SERVER_PORT + 1))
done

echo "Selected port: $SERVER_PORT"

# Start
TARGET_JAR="target/$JAR_NAME"
if [ -f "$TARGET_JAR" ]; then
    echo "Starting application..."
    # Kill previous instances if any (simple check by jar name? risky if multiple projects)
    # Let's just run.
    nohup java -jar "$TARGET_JAR" --server.port=$SERVER_PORT > app.log 2>&1 &
    sleep 2
    if ps -p $! > /dev/null; then
       echo "Application started successfully with PID $!"
       echo "Access at http://81.71.44.180:$SERVER_PORT/swagger-ui/index.html"
    else
       echo "Application failed to start. Check logs:"
       cat app.log
       exit 1
    fi
else
    echo "Build failed. Jar not found."
    exit 1
fi
