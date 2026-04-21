# SDN Firewall and Topology Performance Analysis

## Project Overview
This project demonstrates Software Defined Networking (SDN) using Mininet and POX controller.  
It includes multiple custom topologies and performance analysis using pingall and iperf commands.  
A simple firewall controller is also included for SDN-based traffic control.

---

## Files Included
- `topology.py` → Contains 3 custom Mininet topologies
- `firewall_controller.py` → Simple SDN firewall controller
- `README.md` → Project documentation
- `Screenshots/` → Contains output screenshots for all topology tests

---

## Topologies Implemented

### 1. Topology 1
- 1 Switch
- 2 Hosts

### 2. Topology 2
- 1 Switch
- 4 Hosts

### 3. Topology 3
- 2 Switches
- 4 Hosts

---

## Setup Steps

### 1. Start POX Controller
Open terminal and run:
```bash
cd ~/pox
./pox.py forwarding.l2_learning
