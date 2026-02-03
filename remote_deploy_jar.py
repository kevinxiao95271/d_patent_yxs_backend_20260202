import paramiko
import time
import os

hostname = "81.71.44.180"
username = "root"
password = "Yiguo9527_"

local_jar = "d:\\AiCode\\traegj\\test_yxs\\target\\patent-search-0.0.1-SNAPSHOT.jar"
remote_jar = "/data/d_patent_yxs_backend/patent-search-0.0.1-SNAPSHOT.jar"
local_script = "d:\\AiCode\\traegj\\test_yxs\\run_jar_remote.sh"
remote_script = "/data/d_patent_yxs_backend/run_jar_remote.sh"
base_dir = "/data/d_patent_yxs_backend"

def deploy():
    print(f"Connecting to {hostname}...")
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname, username=username, password=password)
        
        # 1. Clean up remote directory
        print(f"Cleaning up remote directory {base_dir}...")
        # Check if directory exists first to avoid error? rm -rf is safe.
        ssh.exec_command(f"rm -rf {base_dir}")
        ssh.exec_command(f"mkdir -p {base_dir}")
        
        sftp = ssh.open_sftp()
        
        # 2. Upload JAR
        if os.path.exists(local_jar):
            print(f"Uploading JAR {local_jar} to {remote_jar}...")
            sftp.put(local_jar, remote_jar)
        else:
            print(f"Error: Local JAR not found at {local_jar}")
            return

        # 3. Upload Script
        print(f"Uploading Script {local_script} to {remote_script}...")
        sftp.put(local_script, remote_script)
        sftp.close()
        
        # 4. Execute Script
        print("Executing deployment script...")
        ssh.exec_command(f"sed -i 's/\r$//' {remote_script}")
        ssh.exec_command(f"chmod +x {remote_script}")
        
        stdin, stdout, stderr = ssh.exec_command(f"{remote_script}")
        
        # Stream output
        while not stdout.channel.exit_status_ready():
            if stdout.channel.recv_ready():
                print(stdout.channel.recv(1024).decode('utf-8', errors='ignore'), end='')
            if stderr.channel.recv_ready():
                print(stderr.channel.recv(1024).decode('utf-8', errors='ignore'), end='')
            time.sleep(0.1)
            
        print(stdout.read().decode('utf-8', errors='ignore'), end='')
        print(stderr.read().decode('utf-8', errors='ignore'), end='')
        
        exit_status = stdout.channel.recv_exit_status()
        if exit_status == 0:
            print("\nDEPLOYMENT SUCCESSFUL")
        else:
            print(f"\nDEPLOYMENT FAILED with status {exit_status}")

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        ssh.close()

if __name__ == "__main__":
    deploy()
