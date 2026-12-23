import ipaddress

text = input("Enter IP/prefix (e.g. 192.168.1.10/26): ").strip()

try:
    interface = ipaddress.ip_interface(text)
except ValueError:
    print("Invalid IP address or prefix. Use format like 192.168.1.10/26.")
    raise SystemExit(1)

network = interface.network

print(f"Network: {network.network_address}")
print(f"Broadcast: {network.broadcast_address}")
print(f"Subnet mask: {network.netmask}")

if network.prefixlen == 32:
    usable_hosts = 1
elif network.prefixlen == 31:
    usable_hosts = 2
else:
    usable_hosts = network.num_addresses - 2

print(f"Usable hosts: {usable_hosts}")
