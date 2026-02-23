#!/usr/bin/env python3

import argparse
import os
from scapy.all import ARP, Ether, srp


def root_checking():
    if os.geteuid() != 0:
        print("[-] This program must be run with root privileges.!")
        exit()


def arp_scan(interface, target_net):

    print(f"\n[+] Interface : {interface}")
    print(f"[+] Scanning  : {target_net}\n")

    arp_request = ARP(pdst=target_net)
    ether = Ether(dst="ff:ff:ff:ff:ff:ff")

    package = ether / arp_request

    result = srp(
        package,
        iface=interface,
        timeout=2,
        verbose=False
    )[0]

    devices = []

    for sent, received in result:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc
        })

    return devices


def write(devices):

    print("IP Address\t\tMAC Address")
    print("-----------------------------------------")

    for device in devices:
        print(f"{device['ip']}\t\t{device['mac']}")


def main():

    parser = argparse.ArgumentParser(
        description="Simple ARP Network Scanner"
    )

    parser.add_argument(
        "-i", "--interface",
        required=True,
        help="Network interface (eth0, wlan0)"
    )

    parser.add_argument(
        "-t", "--target",
        required=True,
        help="Target Network (Ex: 192.168.1.0/24)"
    )

    args = parser.parse_args()

    root_checking()

    devices = arp_scan(args.interface, args.target)

    write(devices)


if __name__ == "__main__":
    main()
