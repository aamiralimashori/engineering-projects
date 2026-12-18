# Network segmentation with VLANs

**MUET · Computer communication networks lab · Cisco Packet Tracer · 2025**

I built a network with six PCs and three switches, assigned the access ports to VLANs and compared ping results with the port assignments. The useful part of the exercise was changing one setting at a time to distinguish a VLAN mismatch from an IP subnet mismatch.

## Recreate the exercise

Use a central switch with trunk links to two access switches. Allow VLANs 10, 20 and 30 on both links. Use the following example addresses, a /24 mask and no inter-VLAN router. These addresses are illustrative.

| VLAN | Left switch | Right switch |
| --- | --- | --- |
| 10 | PC1 · 192.168.10.11 | PC4 · 192.168.10.14 |
| 20 | PC2 · 192.168.20.12 | PC5 · 192.168.20.15 |
| 30 | PC3 · 192.168.30.13 | PC6 · 192.168.30.16 |

## Connectivity checks

Wait for the links to come up, then compare your results with these expected outcomes.

| Test | Expected | Reason |
| --- | --- | --- |
| PC2 to PC5 | Reachable | The trunks carry VLAN 20 between the two switches. |
| PC2 to PC1 | Unreachable | The two local ports belong to different VLANs and no router connects them. |
| Move PC1 to VLAN 20, keeping its old IP. Repeat the test. | Unreachable | The ports now share a VLAN, but the two IP addresses are in different subnets. |
| Change PC1 to 192.168.20.11/24 and retry from PC2. | Reachable | The VLAN and IP subnet now both match. |

If the same-VLAN test fails, check the port assignments, the VLANs allowed on both trunks and the host masks before changing anything else.

[All engineering projects](../)
