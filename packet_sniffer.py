#!/usr/bin/env python3

import argparse
import scapy.all as scapy


def get_arguments():
    parser = argparse.ArgumentParser(
        description="Capture and analyze network traffic."
    )
    parser.add_argument(
        "-i",
        "--interface",
        required=True,
        help="Network interface to sniff"
    )
    return parser.parse_args()


def process_sniffed_packet(packet):

    # ARP
    if packet.haslayer(scapy.ARP):
        arp = packet[scapy.ARP]

        if arp.op == 1:
            print(
                f"[ARP] Who has {arp.pdst}? "
                f"Tell {arp.psrc}"
            )
        elif arp.op == 2:
            print(
                f"[ARP] {arp.psrc} is at {arp.hwsrc}"
            )

    # DNS
    elif packet.haslayer(scapy.DNS):

        if packet.haslayer(scapy.DNSQR):
            dns_query = packet[scapy.DNSQR]
            query_name = dns_query.qname.decode(
                errors="ignore"
            )

            print(
                f"[DNS] {packet[scapy.IP].src} → "
                f"{packet[scapy.IP].dst} | "
                f"Query: {query_name}"
            )

    # ICMP
    elif packet.haslayer(scapy.ICMP):

        if packet.haslayer(scapy.IP):
            print(
                f"[ICMP] {packet[scapy.IP].src} → "
                f"{packet[scapy.IP].dst}"
            )

    # TCP
    elif packet.haslayer(scapy.TCP):

        if packet.haslayer(scapy.IP):
            ip = packet[scapy.IP]
            tcp = packet[scapy.TCP]

            print(
                f"[TCP] {ip.src}:{tcp.sport} → "
                f"{ip.dst}:{tcp.dport}"
            )

    # UDP
    elif packet.haslayer(scapy.UDP):

        if packet.haslayer(scapy.IP):
            ip = packet[scapy.IP]
            udp = packet[scapy.UDP]

            print(
                f"[UDP] {ip.src}:{udp.sport} → "
                f"{ip.dst}:{udp.dport}"
            )


def sniff(interface):
    print(f"[*] Starting packet sniffer on {interface}")
    print("[*] Press CTRL+C to stop.\n")

    scapy.sniff(
        iface=interface,
        store=False,
        prn=process_sniffed_packet
    )


args = get_arguments()
sniff(args.interface)