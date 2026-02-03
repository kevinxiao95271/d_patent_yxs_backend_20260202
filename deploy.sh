#!/bin/bash
set -e

# Configuration
SERVER_PORT=5051
REPO_URL="https://github.com/kevinxiao95271/d_patent_yxs_backend_20260202.git"
BRANCH="pb_20260202"
BASE_DIR="/data"
PROJECT_DIR="${BASE_DIR}/d_patent_yxs_backend"
JAR_NAME="patent-search-0.0.1-SNAPSHOT.jar"

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# 1. Install Dependencies (Java 8, Git, Maven)
echo "Checking and installing dependencies..."
if [ -f /etc/redhat-release ]; then
    # CentOS/RHEL
    if ! command_exists java; then
        sudo yum install -y java-1.8.0-openjdk-devel
    fi
    if ! command_exists git; then
        sudo yum install -y git
    fi
    if ! command_exists mvn; then
        sudo yum install -y maven
    fi
elif [ -f /etc/debian_version ]; then
    # Ubuntu/Debian
    sudo apt-get update
    if ! command_exists java; then
        sudo apt-get install -y openjdk-8-jdk
    fi
    if ! command_exists git; then
        sudo apt-get install -y git
    fi
    if ! command_exists mvn; then
        sudo apt-get install -y maven
    fi
else
    echo "Unsupported OS. Please install Java 8, Git, and Maven manually."
fi

# 2. Setup Directory
echo "Setting up workspace..."
if [ ! -d "$BASE_DIR" ]; then
    mkdir -p "$BASE_DIR"
fi

if [ -d "$PROJECT_DIR" ]; then
    echo "Directory exists. Pulling latest code..."
    cd "$PROJECT_DIR"
    git fetch origin
    git checkout "$BRANCH"
    git pull origin "$BRANCH"
else
    echo "Cloning repository..."
    cd "$BASE_DIR"
    git clone -b "$BRANCH" "$REPO_URL" "d_patent_yxs_backend"
    cd "$PROJECT_DIR"
fi

# 3. Build Project
echo "Building project in $(pwd)..."
mvn clean package -DskipTests

# 4. Find Available Port
check_port() {
    if command_exists netstat; then
        netstat -tuln | grep ":$1 " > /dev/null
    elif command_exists ss; then
        ss -tuln | grep ":$1 " > /dev/null
    else
        echo "Neither netstat nor ss found. Installing net-tools..."
        if [ -f /etc/redhat-release ]; then
            sudo yum install -y net-tools
        elif [ -f /etc/debian_version ]; then
            sudo apt-get install -y net-tools
        fi
        netstat -tuln | grep ":$1 " > /dev/null
    fi
}

echo "Checking port availability..."
while check_port $SERVER_PORT; do
    echo "Port $SERVER_PORT is in use. Trying next port..."
    SERVER_PORT=$((SERVER_PORT + 1))
done

echo "Selected port: $SERVER_PORT"

# 5. Stop Previous Instance (if any running from this jar - optional simple check)
# This might be tricky if multiple instances exist, skipping for safety or doing a simple pkill by jar name pattern?
# Let's just run the new one as requested.

# 6. Start Application
TARGET_JAR="target/$JAR_NAME"
if [ -f "$TARGET_JAR" ]; then
    echo "Starting application on port $SERVER_PORT..."
    nohup java -jar "$TARGET_JAR" --server.port=$SERVER_PORT > app.log 2>&1 &
    PID=$!
    echo "Application started with PID $PID"
    echo "Logs are being written to $PROJECT_DIR/app.log"
    echo "Deployment Complete. Access at http://<Server-IP>:$SERVER_PORT/swagger-ui/index.html"
else
    echo "Build failed. Jar not found."
    exit 1
fi
