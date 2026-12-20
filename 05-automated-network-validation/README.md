# Lab 05 — Automated Network Validation

**Environment:** Cisco Modeling Labs (CML) | Nordbridge Logistics (simulated enterprise)

**Tools:** Python, Paramiko, Cisco IOS, Ubuntu, SSH

## Business Problem

The IT team needs to check whether the network is working correctly after configuration changes. Logging into every router and switch to check VLANs, trunks and routing takes time.

## Solution

I created a Python script that connects to all four devices over SSH, runs verification commands and reports PASS or FAIL for each check.

| Device | Management IP | Validation |
| --- | --- | --- |
| SW1 | 192.168.1.11 | VLANs 10, 20, 30 and Gi0/1 trunk |
| SW2 | 192.168.1.12 | VLANs 10, 20, 30 and Gi0/0 trunk |
| R1 | 192.168.1.21 | OSPF neighbor and loopback ping |
| R2 | 192.168.1.22 | OSPF neighbor and loopback ping |

- [Python validation script](validate.py)

```bash
python3 validate.py
```

## Result

| Check | Passed |
| --- | --- |
| Active VLANs | 6/6 |
| Operational static trunks | 2/2 |
| OSPF FULL adjacency | 2/2 |
| Loopback ping (100% success) | 2/2 |
| **Total** | **12/12** |

![Automated network validation results](evidence/01-validation-results.png)

All 12 checks passed in one execution. The script provides a quick way to verify the configured network without manually checking each device. The healthy network was tested; deliberate fault injection was not performed.
