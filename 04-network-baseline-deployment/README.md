# Lab 04 — Network Baseline Deployment

**Environment:** Cisco Modeling Labs (CML) | Nordbridge Logistics (simulated enterprise)

**Tools:** Ansible, Cisco IOS, Ubuntu, SSH

## Business Problem

The IT team needs consistent settings across its routers and switches. Missing interface descriptions make it harder to identify connections during troubleshooting.

The initial checks showed that the router interfaces had no descriptions.

![Initial interface descriptions](evidence/01-before-descriptions.webp)

## Solution

I used one Ansible playbook to deploy common logging settings and device-specific interface descriptions on two switches and two routers.

- Log timestamps with millisecond precision
- 16 KB local logging buffer at informational level
- Interface descriptions for trunk, management and transit links

| Device | Interface | Description |
| --- | --- | --- |
| SW1 | Gi0/1 | Trunk-to-SW2 |
| SW2 | Gi0/0 | Trunk-to-SW1 |
| R1 | Gi0/0 | Management |
| R1 | Gi0/1 | Transit-to-R2 |
| R2 | Gi0/0 | Management |
| R2 | Gi0/1 | Transit-to-R1 |

- [Baseline playbook](baseline.yml)
- [Switch inventory](../01-vlan-trunk-automation/inventory.ini)
- [Router inventory](../02-ospf-routing-automation/routers.ini)

```bash
ansible-playbook -i ../01-vlan-trunk-automation/inventory.ini -i ../02-ospf-routing-automation/routers.ini baseline.yml
```

![Successful deployment](evidence/02-playbook-result.png)

## Result

Both tasks completed on all four devices with no failures.

**Interface descriptions:** The router management and transit descriptions were confirmed using `show interfaces description`.

![Interface descriptions after deployment](evidence/03-interface-validation.webp)

**Logging:** The configured timestamp and buffer settings were checked in the running configuration.

![Logging configuration](evidence/04-logging-validation.webp)

**Idempotency:** The second playbook run returned `ok=2`, `changed=0`, `unreachable=0` and `failed=0` on all four devices.

![Idempotency results](evidence/05-idempotency.png)

The lab demonstrated consistent baseline deployment with no unnecessary changes on subsequent runs.
