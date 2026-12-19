# Network segmentation with VLANs

**MUET · Computer communication networks lab · Cisco Packet Tracer · 2025**

In my lab exercise I placed six PCs on two access switches and linked both switches through a central one. The surprise was that two PCs on opposite sides of the diagram could share a network while two neighbours on the same switch belonged to different groups.

## Explore the diagram

[Download the project ZIP](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip), extract it and open **vlan-lab/demo.html**. Choose one of the four examples. The dark boxes mark the selected pair.

[![PC2 and PC5 are connected to different access switches. Both belong to VLAN 20 and the same illustrated subnet.](preview.png)](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip)

## Recreate the exercise

The classroom diagram has two trunks carrying VLANs 10, 20 and 30. The example addresses use a /24 mask. There is no router in the diagram.

| VLAN | Left switch | Right switch |
| --- | --- | --- |
| 10 | PC1 · 192.168.10.11 | PC4 · 192.168.10.14 |
| 20 | PC2 · 192.168.20.12 | PC5 · 192.168.20.15 |
| 30 | PC3 · 192.168.30.13 | PC6 · 192.168.30.16 |

## Connectivity checks

| Example | Expected outcome in this layout |
| --- | --- |
| PC2 and PC5 | Same VLAN and subnet across the switches. |
| PC2 and PC1 | Different VLANs and subnets on the same switch. |
| PC1 assigned to VLAN 20 with its original address | VLAN labels agree, but the subnet labels differ. |
| PC1 in VLAN 20 with address 192.168.20.11/24 | Both labels now match PC2. |

I used these cases to keep track of two separate settings during the lab. The browser diagram compares fixed labels offline. It contains no live devices or captured traffic.

[All engineering projects](../)
