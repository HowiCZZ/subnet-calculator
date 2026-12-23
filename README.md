# Subnet Calculator
A Python program that takes an IP address and prefix, and shows details about the subnet.

## How to run
```
python subnet.py
```

## Example
Input: `192.168.1.10/26`
```
Network: 192.168.1.0
Broadcast: 192.168.1.63
Subnet mask: 255.255.255.192
Usable hosts: 62
```

## Notes
A /31 has 2 usable addresses (point-to-point links), and a /32 is a single host.
