# SDN Packet Logger using POX

This project demonstrates Software Defined Networking using Mininet and POX controller.

## Features
- Packet capture using controller events
- Header extraction (MAC, IP)
- Protocol identification (TCP, UDP, ICMP)
- Real-time logging
- File-based logging

## How to Run
1. Start POX:
   ./pox.py log.level --INFO forwarding.l2_learning packet_logger

2. Start Mininet:
   sudo mn --controller=remote

3. Generate traffic:
   pingall
