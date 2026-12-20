import paramiko
from pathlib import Path
from getpass import getpass

devices = {
    "SW1": "192.168.1.11",
    "SW2": "192.168.1.12",
    "R1": "192.168.1.21",
    "R2": "192.168.1.22"
}

password = getpass("SSH password: ")
Path("backups").mkdir(exist_ok=True)

def read_output(shell):
    output = ""
    while True:
        output += shell.recv(65535).decode(errors="replace")
        if output.strip().endswith("#"):
            return output

for name, ip in devices.items():
    try:
        with paramiko.SSHClient() as ssh:
            ssh.load_system_host_keys()
            ssh.set_missing_host_key_policy(paramiko.WarningPolicy())
            ssh.connect(ip, username="admin", password=password,
                        look_for_keys=False, allow_agent=False, timeout=15)

            shell = ssh.invoke_shell()
            shell.settimeout(30)
            read_output(shell)

            shell.send("terminal length 0\n")
            read_output(shell)

            shell.send("show running-config\n")
            config = read_output(shell)

            if "Current configuration" not in config:
                raise ValueError("Configuration not received")

            Path(f"backups/{name}.txt").write_text(config)
            print(f"[SUCCESS] {name} backup saved")

    except Exception as error:
        print(f"[FAILED] {name}: {error}")
