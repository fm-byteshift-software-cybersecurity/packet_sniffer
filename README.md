# Packet Sniffer

A lightweight Python command-line utility for capturing and analyzing network traffic on a Linux network interface.

The tool uses Scapy to inspect captured packets and identify common network protocols, displaying relevant source, destination, and protocol information through a simple command-line interface.

## Features

* Select the network interface to monitor from the command line.
* Capture live network traffic using Scapy.
* Identify ARP packets and display IP-to-MAC resolution information.
* Identify DNS queries and display source, destination, and queried domain.
* Identify ICMP traffic and display source and destination addresses.
* Identify TCP traffic and display source and destination IP addresses and ports.
* Identify UDP traffic and display source and destination IP addresses and ports.
* Simple command-line interface built with Python's `argparse`.

## Requirements

* Linux
* Python 3
* Scapy
* Root privileges

## Usage

```bash
python3 packet_sniffer.py -i <interface>
```

Example:

```bash
python3 packet_sniffer.py -i eth0
```

### Arguments

| Argument            | Description                  |
| ------------------- | ---------------------------- |
| `-i`, `--interface` | Network interface to monitor |

## Example

```text
root@kali:~# python3 packet_sniffer.py -i eth0

[*] Starting packet sniffer on eth0
[*] Press CTRL+C to stop.

[DNS] 192.168.44.128 → 192.168.44.2 | Query: example.com.
[TCP] 192.168.44.128:54294 → 13.89.179.15:443
[TCP] 13.89.179.15:443 → 192.168.44.128:54294
[ARP] 192.168.44.2 is at 00:0c:29:12:34:56
```

## How It Works

The utility follows a simple workflow:

1. Parse the network interface using `argparse`.
2. Start Scapy's packet capture on the selected interface.
3. Pass each captured packet to the packet processing function.
4. Identify the protocol based on the packet layers.
5. Extract relevant network information.
6. Display the information through the command line.

Packet capture is performed using Scapy's `sniff()` function with live packet processing.

## Technical Details

### ARP Traffic

The utility identifies ARP request and response packets.

ARP requests are displayed using the queried IP address and requesting host:

```text
[ARP] Who has 192.168.44.2? Tell 192.168.44.128
```

ARP responses display the relationship between an IP address and its MAC address:

```text
[ARP] 192.168.44.2 is at 00:0c:29:12:34:56
```

### DNS Traffic

DNS queries are identified through the `DNS` and `DNSQR` layers.

The utility extracts and displays the queried domain:

```text
[DNS] 192.168.44.128 → 192.168.44.2 | Query: example.com.
```

### TCP Traffic

TCP packets are displayed with their source and destination IP addresses and ports:

```text
[TCP] 192.168.44.128:54294 → 13.89.179.15:443
```

The format follows:

```text
source_ip:source_port → destination_ip:destination_port
```

### UDP Traffic

UDP packets are displayed using the same source and destination format:

```text
[UDP] 192.168.44.128:5353 → 224.0.0.251:5353
```

### ICMP Traffic

ICMP packets are displayed with their source and destination IP addresses:

```text
[ICMP] 192.168.44.128 → 8.8.8.8
```

## Security Considerations

Packet capture provides visibility into network communications and may expose sensitive network metadata depending on the traffic being monitored.

Modern network protocols commonly use encryption, such as TLS for HTTPS traffic, which prevents the application-layer contents from being directly read from captured packets.

Use this tool only on systems and networks where you have authorization to monitor network traffic.

## License

This project is provided for authorized security testing, network administration, network monitoring, and educational use.

---

## 👤 Maintained By
This project is developed and maintained by **FM ByteShift Software**

**Fernando Magalhães** CEO – FM ByteShift Software  
✉️ [contact@fmbyteshiftsoftware.com](mailto:contact@fmbyteshiftsoftware.com)  
🌐 [fmbyteshiftsoftware.com](https://fmbyteshiftsoftware.com) 
