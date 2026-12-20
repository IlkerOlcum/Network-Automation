# Lab 01 — VLAN and Trunk Automation

**Environment:** Cisco Modeling Labs (CML) | Nordbridge Logistics (simulated enterprise)

**Tools:** Ansible, Cisco IOSvL2, Ubuntu, SSH

## Business Problem

The company needs three department VLANs on two switches. Manually configuring each switch takes repetitive work and can lead to inconsistent VLAN and trunk settings.

The initial checks confirmed that VLANs 10, 20 and 30 did not exist on either switch.

![Initial VLAN state](evidence/02-before-vlans.webp)

## Solution

I used an Ubuntu automation controller and Ansible to configure both switches from one playbook.

![CML topology](evidence/01-topology.png)

| Device | Management IP | Trunk interface |
| --- | --- | --- |
| SW1 | 192.168.1.11 | Gi0/1 |
| SW2 | 192.168.1.12 | Gi0/0 |
| Ubuntu | 192.168.1.100 | — |

The playbook creates VLAN 10 (HR), VLAN 20 (IT) and VLAN 30 (Logistics), configures static 802.1Q trunks and disables DTP negotiation. VLAN 1 remains allowed for lab management connectivity.

- [Ansible inventory](inventory.ini)
- [VLAN and trunk playbook](vlan-trunk.yml)

Enter the lab SSH password once in the terminal; the inventory reads it from an environment variable rather than storing it in the repository.

```bash
read -rsp "Lab password: " LAB_SSH_PASSWORD
export LAB_SSH_PASSWORD
echo
ansible-playbook -i inventory.ini vlan-trunk.yml
```

The lab uses legacy IOSvL2 SSH algorithms and Paramiko for compatibility. Production devices should use current SSH algorithms and appropriate credential management.

![Successful playbook run](evidence/03-playbook-result.png)

## Result

| Validation | SW1 | SW2 |
| --- | --- | --- |
| VLAN 10 — HR | Active | Active |
| VLAN 20 — IT | Active | Active |
| VLAN 30 — Logistics | Active | Active |
| Static 802.1Q trunk | Trunking | Trunking |
| Allowed and forwarding VLANs | 1,10,20,30 | 1,10,20,30 |

**VLAN validation**

![VLAN verification](evidence/04-vlan-validation.webp)

**Trunk validation**

![Trunk verification](evidence/05-trunk-validation.webp)

**Idempotency**

After deployment, the same playbook was run again. Both switches reported `ok=2`, `changed=0`, `unreachable=0` and `failed=0`.

![Idempotency verification](evidence/06-idempotency.webp)

The lab demonstrated consistent VLAN and trunk deployment across two switches and repeatable configuration without unnecessary changes. Service-VLAN end-to-end traffic, DTP operational state and startup-config persistence were not separately tested.
