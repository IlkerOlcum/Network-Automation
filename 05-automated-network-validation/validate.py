import paramiko
import re
from getpass import getpass

devices = {
    "SW1": "192.168.1.11",
    "SW2": "192.168.1.12",
    "R1": "192.168.1.21",
    "R2": "192.168.1.22"
}

password = getpass("SSH password: ")

def read_output(shell):
    output = ""
    while True:
        data = shell.recv(65535)
        if not data:
            raise ConnectionError("SSH disconnected")
        output += data.decode(errors="replace")
        if output.strip().endswith("#"):
            return output

def run(shell, command):
    shell.send(command + "\n")
    return read_output(shell)

def check(test, result):
    print(f"[{'PASS' if result else 'FAIL'}] {test}")

for name, ip in devices.items():
    print(f"\n--- {name} ---")

    try:
        with paramiko.SSHClient() as ssh:
            ssh.load_system_host_keys()
            ssh.set_missing_host_key_policy(paramiko.WarningPolicy())
            ssh.connect(ip, username="admin", password=password,
                        look_for_keys=False, allow_agent=False, timeout=15)

            shell = ssh.invoke_shell()
            shell.settimeout(30)
            read_output(shell)
            run(shell, "terminal length 0")

            if name.startswith("SW"):
                vlans = run(shell, "show vlan brief")

                for vlan in [10, 20, 30]:
                    check(f"VLAN {vlan} active",
                          re.search(rf"^{vlan}\s+\S+\s+active\b",
                                    vlans, re.M))

                trunk = run(shell, "show interfaces trunk")
                port = "Gi0/1" if name == "SW1" else "Gi0/0"

                check("Trunk operational",
                      re.search(rf"^{port}\s+on\s+802\.1q\s+trunking",
                                trunk, re.M | re.I))

            else:
                ospf = run(shell, "show ip ospf neighbor")
                peer = "10.2.2.2" if name == "R1" else "10.1.1.1"
                source = "10.1.1.1" if name == "R1" else "10.2.2.2"

                check("OSPF neighbor FULL",
                      re.search(rf"^{re.escape(peer)}\s+\d+\s+FULL/",
                                ospf, re.M))

                ping = run(shell, f"ping {peer} source {source}")
                check("Ping connectivity",
                      "Success rate is 100 percent" in ping)

    except Exception as error:
        print(f"[FAIL] {name}: {error}")
