# Basic Network Sniffer using Python (Scapy)

## Project Overview

This project is a simple network packet sniffer developed using Python and the Scapy library. It captures live network packets and displays important information such as the source IP address, destination IP address, protocol type, source and destination ports, and packet payload (when available).

The project helps in understanding how data travels across a network and introduces the fundamentals of network packet analysis.

---

## Objectives

- Capture live network traffic.
- Analyze packet structure.
- Display Source IP and Destination IP.
- Identify network protocols (TCP, UDP, ICMP).
- Display source and destination ports.
- View packet payloads when available.
- Understand basic network communication.

---

## Technologies Used

- Python 3
- Scapy
- Kali Linux
- VirtualBox

---

## Installation

Update the system:

```bash
sudo apt update
```

Install Scapy:

```bash
sudo apt install python3-scapy -y
```

---

## Project Structure

```
Task1-NetworkSniffer/
│
├── sniffer.py
├── README.md
└── screenshots/
```

---

## Running the Project

Navigate to the project directory:

```bash
cd ~/Task1-NetworkSniffer
```

Run the packet sniffer:

```bash
sudo python3 sniffer.py
```

Generate network traffic in another terminal:

```bash
ping google.com
```

or

```bash
curl https://example.com
```

---

## Sample Output

```
============================================================
Source IP       : 10.0.2.15
Destination IP  : 142.250.183.14
Protocol        : TCP
Source Port     : 53022
Destination Port: 443

============================================================
Source IP       : 10.0.2.15
Destination IP  : 8.8.8.8
Protocol        : ICMP
```

---

## Key Features

- Live packet capture
- Displays Source IP Address
- Displays Destination IP Address
- Detects TCP, UDP and ICMP protocols
- Displays source and destination ports
- Shows packet payload (if available)
- Simple and beginner-friendly implementation

---

## Learning Outcomes

After completing this project, I learned:

- Basics of packet sniffing
- TCP/IP networking fundamentals
- Working with the Scapy library
- Capturing and analyzing live network traffic
- Understanding common network protocols
- Python scripting for cybersecurity applications

---

## Future Enhancements

- Save captured packets to a PCAP file
- Add protocol-based filtering
- Export captured data to CSV
- Develop a graphical user interface
- Perform real-time traffic analysis

---

## Author

**JANANI M**

B.E. Computer Science and Engineering (Cyber Security)

Passionate about Network Security, Ethical Hacking, and Secure Software Development.
