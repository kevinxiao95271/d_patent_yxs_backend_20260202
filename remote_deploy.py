import paramiko
import time
import os

hostname = "81.71.44.180"
username = "root"
password = "Yiguo9527_"

local_zip = "d:\\AiCode\\traegj\\test_yxs\\project.zip"
remote_zip = "/root/project.zip"
local_script = "d:\\AiCode\\traegj\\test_yxs\\run_remote.sh"
remote_script = "/root/run_remote.sh"

def deploy():
    print(f"Connecting to {hostname}...")
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname, username=username, password=password)
        
        sftp = ssh.open_sftp()
        print(f"Uploading {local_zip}...")
        sftp.put(local_zip, remote_zip)
        print(f"Uploading {local_script}...")
        sftp.put(local_script, remote_script)
        sftp.close()
        
        print("Executing deployment script...")
        # Fix line endings just in case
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
