import paramiko

hostname = "81.71.44.180"
username = "root"
password = "Yiguo9527_"

def check():
    print(f"Connecting to {hostname}...")
    try:
        ssh = paramiko.SSHClient()
        ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
        ssh.connect(hostname, username=username, password=password)
        
        commands = [
            "ps -ef | grep java",
            "cat /data/d_patent_yxs_backend/app.log",
            "netstat -tuln | grep 50"
        ]
        
        for cmd in commands:
            print(f"\n--- Executing: {cmd} ---")
            stdin, stdout, stderr = ssh.exec_command(cmd)
            print(stdout.read().decode('utf-8'))
            print(stderr.read().decode('utf-8'))

    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        ssh.close()

if __name__ == "__main__":
    check()
