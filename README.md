# 🔍 ARP Network Scanner

A simple ARP scanning tool that discovers active devices on a network and lists them with their IP and MAC addresses.

## Requirements

- Python 3.x
- Scapy library
- Root / sudo privileges

```bash
pip install scapy
```

## Usage

```bash
sudo python3 arp_scanner.py -i <interface> -t <target_network>
```

### Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| `-i`, `--interface` | Network interface | `eth0`, `wlan0` |
| `-t`, `--target` | Target network (CIDR) | `192.168.1.0/24` |

### Examples

```bash
# Scan using Ethernet interface
sudo python3 arp_scanner.py -i eth0 -t 192.168.1.0/24

# Scan using Wi-Fi interface
sudo python3 arp_scanner.py -i wlan0 -t 10.0.0.0/24
```

## Sample Output

```
[+] Interface : eth0
[+] Scanning  : 192.168.1.0/24

IP Address              MAC Address
-----------------------------------------
192.168.1.1             aa:bb:cc:dd:ee:ff
192.168.1.105           11:22:33:44:55:66
```

## Notes

- The program **requires root privileges** to run.
- Only scan networks you **own or have permission** to scan. Unauthorized scanning may be illegal.