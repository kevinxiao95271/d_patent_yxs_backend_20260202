#!/bin/bash
set -e

# Configuration
TARGET_PORT=5053
BASE_DIR="/data/d_patent_yxs_backend"
JAR_NAME="patent-search-0.0.1-SNAPSHOT.jar"

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Kill process on specific port
kill_port() {
    local port=$1
    echo "Checking port $port..."
    if command_exists netstat; then
        pid=$(netstat -tulpn | grep ":$port " | awk '{print $7}' | cut -d'/' -f1)
    elif command_exists ss; then
        pid=$(ss -tulpn | grep ":$port " | awk '{print $6}' | cut -d',' -f2 | cut -d'=' -f2)
    fi
    
    if [ ! -z "$pid" ]; then
        echo "Killing process $pid on port $port..."
        kill -9 $pid || true
        sleep 2
    fi
}

# Cleanup ports 5051-5054
for port in {5051..5054}; do
    kill_port $port
done

# Start Application
cd "$BASE_DIR"
if [ -f "$JAR_NAME" ]; then
    echo "Starting application on port $TARGET_PORT..."
    nohup java -jar "$JAR_NAME" --server.port=$TARGET_PORT > app.log 2>&1 &
    sleep 3
    if ps -p $! > /dev/null; then
       echo "Application started successfully with PID $!"
       echo "Access at http://81.71.44.180:$TARGET_PORT/swagger-ui/index.html"
    else
       echo "Application failed to start. Check logs:"
       cat app.log
       exit 1
    fi
else
    echo "Error: $JAR_NAME not found in $BASE_DIR"
    exit 1
fi
