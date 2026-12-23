import ipaddress

text = input("Enter IP/prefix (e.g. 192.168.1.10/26): ").strip()
interface = ipaddress.ip_interface(text)
network = interface.network

print(f"Network: {network.network_address}")
print(f"Broadcast: {network.broadcast_address}")
print(f"Subnet mask: {network.netmask}")
