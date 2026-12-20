# Lab 02 — OSPF Routing Automation

**Environment:** Cisco Modeling Labs (CML) | Nordbridge Logistics (simulated enterprise)

**Tools:** Ansible, Cisco IOSv, Ubuntu, SSH

## Business Problem

The company needs to connect two routers using dynamic routing. Configuring each router manually takes time and can lead to inconsistent routing settings.

Initially, both transit interfaces were shutdown and had no IP address.

![Initial interface state](evidence/02-before-interfaces.webp)

## Solution

I used one Ansible playbook to configure the router-to-router link, loopback interfaces and OSPF area 0 on both routers.

![Router and switch topology](evidence/01-router-topology.webp)

| Device | Management IP (Gi0/0) | Transit IP (Gi0/1) | Loopback0 |
| --- | --- | --- | --- |
| R1 | 192.168.1.21 | 10.0.12.1/30 | 10.1.1.1/32 |
| R2 | 192.168.1.22 | 10.0.12.2/30 | 10.2.2.2/32 |

- [Ansible inventory](routers.ini)
- [OSPF playbook](ospf.yml)

```bash
ansible-playbook -i routers.ini ospf.yml
```

All four tasks completed successfully on both routers.

![Successful playbook run](evidence/03-playbook-result.png)

## Result

**OSPF adjacency:** Both routers reached the FULL state. R2 became DR and R1 became BDR.

![OSPF neighbor verification](evidence/04-ospf-neighbors.webp)

**Routing table:** R1 learned 10.2.2.2/32 via OSPF through 10.0.12.2.

![OSPF route verification](evidence/05-ospf-route.png)

**Connectivity:** Ping from 10.1.1.1 to 10.2.2.2 succeeded with 100% success (5/5 packets).

![Loopback connectivity test](evidence/06-connectivity-test.png)

**Idempotency:** Running the same playbook again returned `ok=4`, `changed=0`, `unreachable=0` and `failed=0` on both routers.

![Idempotency verification](evidence/07-idempotency.png)

The lab demonstrated repeatable OSPF deployment and working connectivity between two routers without manually configuring each device.
