# Lab 03 — Automated Configuration Backups

**Environment:** Cisco Modeling Labs (CML) | Nordbridge Logistics (simulated enterprise)

**Tools:** Python, Paramiko, Cisco IOS, Ubuntu, SSH

## Business Problem

The company needs to keep copies of network device configurations. If a device fails or a configuration is changed incorrectly, a backup can help restore its settings. Manually collecting configurations from every device takes time.

## Solution

I created a Python script that connects to four Cisco devices using SSH, runs `show running-config` and saves the output to a separate file for each device.

| Device | Management IP | Backup file |
| --- | --- | --- |
| SW1 | 192.168.1.11 | SW1.txt |
| SW2 | 192.168.1.12 | SW2.txt |
| R1 | 192.168.1.21 | R1.txt |
| R2 | 192.168.1.22 | R2.txt |

- [Python backup script](backup.py)

```bash
python3 backup.py
ls -lh backups/
```

## Result

| Device | Backup status | File size |
| --- | --- | --- |
| SW1 | Success | 3.2 KB |
| SW2 | Success | 3.2 KB |
| R1 | Success | 3.6 KB |
| R2 | Success | 3.6 KB |

![Successful execution and backup files](evidence/01-backup-verification.png)

All four devices were backed up in one script execution. The files were generated and verified in the backup directory. Restore testing was outside this lab's scope.

The actual device configurations are excluded from the repository.
