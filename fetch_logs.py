import paramiko

hostname = "81.71.44.180"
username = "root"
password = "Yiguo9527_"

def fetch_logs():
    print(f"Connecting to {hostname}...")
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname, username=username, password=password)
        
        # Grep for Exception and show context
        cmd = "grep -C 5 \"Exception\" /data/d_patent_yxs_backend/app.log | tail -n 50"
        print(f"\n--- Executing: {cmd} ---")
        stdin, stdout, stderr = ssh.exec_command(cmd)
        print(stdout.read().decode('utf-8', errors='ignore'))
        print(stderr.read().decode('utf-8', errors='ignore'))

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        ssh.close()

if __name__ == "__main__":
    fetch_logs()
