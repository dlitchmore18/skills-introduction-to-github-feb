#!/usr/bin/env python3

import sys
import ipaddress

def calculate_gateway(subnet_str):
    """Calculate the gateway (first usable IP) from a subnet"""
    try:
        network = ipaddress.IPv4Network(subnet_str, strict=False)
        gateway = network.network_address + 1
        return str(gateway)
    except ValueError as e:
        print(f"Error parsing subnet: {e}")
        return None

def generate_idf_config(ip_subnet, hostname):
    """Generate RSC configuration file content for MikroTik netPower-IDF"""

    gateway = calculate_gateway(ip_subnet)
    if not gateway:
        print("Failed to calculate gateway")
        return None

    ip_with_mask = ip_subnet
    network = ipaddress.IPv4Network(ip_subnet, strict=False)
    network_address = str(network.network_address)

    # RSC file content for IDF
    rsc_content = f"""# MikroTik netPower-IDF Configuration
# Generated for: {hostname}
# Management IP: {ip_with_mask}
# Gateway: {gateway}
# Network: {network_address}

# SNMP Configuration
/snmp community add name=andrena
/snmp set enabled=yes
/snmp set trap-community=andrena

# Discovery Settings
/ip neighbor discovery-settings set discover-interface-list=all

# Bridge Configuration
/interface bridge set number=0 name=vlan_bridge vlan-filtering=yes

# User Management
/user add name=andrena_admin password="@ddition4lSupplyDepots358!" group=full
/system identity set name={hostname}

# Bridge Port Configuration
/interface bridge port set numbers=0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 comment=OpenWifi pvid=998
/interface bridge port set numbers=16,17 comment=UpLink

# VLAN Interface Configuration
/interface vlan add interface=vlan_bridge name=vlan999-Mgmt vlan-id=999
/interface vlan add interface=vlan_bridge name=vlan998-Mgmt vlan-id=998

# Wireless Security Profiles
/interface wireless security-profiles set [ find default=yes ] supplicant-identity=MikroTik

# Bridge VLAN Configuration
/interface bridge vlan add bridge=vlan_bridge tagged=sfp-sfpplus1,sfp-sfpplus2,vlan_bridge vlan-ids=999
/interface bridge vlan add bridge=vlan_bridge tagged=sfp-sfpplus1,sfp-sfpplus2,vlan_bridge untagged=ether1,ether2,ether3,ether4,ether5,ether6,ether7,ether8,ether9,ether10,ether11,ether12,ether13,ether14,ether15,ether16 vlan-ids=998
/interface bridge vlan add bridge=vlan_bridge tagged="vlan_bridge,sfp-sfpplus1,sfp-sfpplus2,ether1,ether2,ether3,ether4,ether5,ether6,ether7,ether8,ether9,ether10,ether11,ether12,ether13,ether14,ether15,ether16" vlan-ids="2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59,60,61,62,63,64,65,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,161,162,163,164,165,166,167,168,169,170,171,172,173,174,175,176,177,178,179,180,181,182,183,184,185,186,187,188,189,190,191,192,193,194,195,196,197,198,199,200,201,202,203,204,205,206,207,208,209,210,211,212,213,214,215,216,217,218,219,220,221,222,223,224,225,226,227,228,229,230,231,232,233,234,235,236,237,238,239,240,241,242,243,244,245,246,247,248,249,250,251,252,253,254,255,256,257,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,288,289,290,291,292,293,294,295,296,297,298,299,300,301,302,303,304,305,306,307,308,309,310,311,312,313,314,315,316,317,318,319,320,321,322,323,324,325,326,327,328,329,330,331,332,333,334,335,336,337,338,339,340,341,342,343,344,345,346,347,348,349,350,351,352,353,354,355,356,357,358,359,360,361,362,363,364,365,366,367,368,369,370,371,372,373,374,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400"

# IP Address Configuration
/ip address add address=192.168.5.2/24 interface=sfp-sfpplus2 network=192.168.5.0
/ip address add address={ip_with_mask} interface=vlan999 network={network_address}

# DNS Configuration
/ip dns set servers=8.8.8.8

# Default Route
/ip route add distance=1 gateway={gateway}

# Prometheus User
/user group add name=prometheus policy=ssh,read,api
/user add name=prometheus password="turk3yT@il22*" group=prometheus

# Logging Configuration
/system logging action set 3 bsd-syslog=yes remote=172.20.64.193 remote-port=5140
/system logging add action=remote topics=warning
/system logging add action=remote topics=critical
/system logging add action=remote topics=error
/system logging add action=remote topics=info

# System Settings
/system routerboard settings set boot-os=router-os

# ROM Monitor
/tool romon set enabled=yes

# Remove default admin user (do this last)
/user remove admin
"""

    return rsc_content

def generate_rb5009_config(ip_subnet, hostname, netmaker_ip, netmaker_private_key, netmaker_public_key, vlan900_ip):
    """Generate RSC configuration file content for MikroTik RB5009"""

    gateway = calculate_gateway(ip_subnet)
    if not gateway:
        print("Failed to calculate gateway")
        return None

    ip_with_mask = ip_subnet
    network = ipaddress.IPv4Network(ip_subnet, strict=False)
    network_address = str(network.network_address)

    # RSC file content for RB5009
    rsc_content = f"""# MikroTik RB5009 Configuration
# Generated for: {hostname}
# Management IP: {ip_with_mask}
# Gateway: {gateway}
# Network: {network_address}

# Bridge Configuration
/interface bridge add auto-mac=yes name=vlan_bridge protocol-mode=none vlan-filtering=yes

# Ethernet Configuration
/interface ethernet set [ find default-name=ether2 ] poe-out=forced-on
/interface ethernet set [ find default-name=ether3 ] poe-out=forced-on
/interface ethernet set [ find default-name=ether4 ] poe-out=forced-on
/interface ethernet set [ find default-name=ether5 ] poe-out=forced-on
/interface ethernet set [ find default-name=sfp-sfpplus1 ] comment=Uplink-SDN
/interface ethernet set [ find default-name=ether1 ] comment=Uplink

# VLAN Interface Configuration
/interface vlan add interface=vlan_bridge name=vlan2 vlan-id=2
/interface vlan add interface=vlan_bridge name=vlan900-PTMP-Mgmt vlan-id=900
/interface vlan add interface=vlan_bridge name=vlan998-Mgmt vlan-id=998
/interface vlan add interface=vlan_bridge name=vlan999-Mgmt vlan-id=999

# IP Pool Configuration
/ip pool add name=default-pool ranges=192.168.2.16-192.168.3.254
/ip pool add name=dhcp_pool2 ranges=10.0.0.10-10.0.255.254

# DHCP Server Configuration
/ip dhcp-server add address-pool=default-pool interface=vlan998-Mgmt lease-time=1d name=default-dhcp
/ip dhcp-server add address-pool=dhcp_pool2 interface=vlan2 lease-time=1d name=dhcp2

# SNMP Configuration
/snmp community add addresses=::/0 name=andrena

# Bridge Port Configuration
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether8
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether2 pvid=900
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether3 pvid=900
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether4 pvid=900
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether5 pvid=900
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether6
/interface bridge port add bridge=vlan_bridge comment=defconf interface=ether7

# Discovery Settings
/ip neighbor discovery-settings set discover-interface-list=all

# Bridge VLAN Configuration
/interface bridge vlan add bridge=vlan_bridge tagged=ether8,ether7,vlan_bridge vlan-ids=998,999
/interface bridge vlan add bridge=vlan_bridge tagged=vlan_bridge vlan-ids=2
/interface bridge vlan add bridge=vlan_bridge tagged=vlan_bridge untagged=ether2,ether3,ether4,ether5 vlan-ids=900

# IP Address Configuration
/ip address add address=192.168.88.1/24 comment=defconf interface=vlan_bridge network=192.168.88.0
/ip address add address={ip_with_mask} interface=vlan999-Mgmt network={network_address}
/ip address add address=192.168.2.1/23 interface=vlan998-Mgmt network=192.168.2.0
/ip address add address={vlan900_ip} interface=vlan900-PTMP-Mgmt
/ip address add address=10.0.0.1/16 interface=vlan2 network=10.0.0.0

# DHCP Client Configuration
/ip dhcp-client add interface=sfp-sfpplus1
/ip dhcp-client add interface=ether1

# DHCP Server Network Configuration
/ip dhcp-server network add address=10.0.0.0/16 dns-server=8.8.8.8 gateway=10.0.0.1
/ip dhcp-server network add address=192.168.2.0/23 dns-server=8.8.8.8 gateway=192.168.2.1

# WireGuard Configuration
/interface/wireguard/add name=netmaker private-key="{netmaker_private_key}"
/interface/wireguard/peers/add interface=netmaker allowed-address=0.0.0.0/0 persistent-keepalive=20 endpoint-address=45.55.183.135 endpoint-port=443 public-key="{netmaker_public_key}"
/ip address add address={netmaker_ip}/32 interface=netmaker
/ip route add dst-address=100.120.64.0/20 gateway=netmaker

# DNS Configuration
/ip dns set allow-remote-requests=yes servers=8.8.8.8

# Firewall Configuration
/ip firewall filter add action=accept chain=input src-address=89.28.2.204
/ip firewall filter add action=reject chain=input in-interface=ether1 port=21,22,23,80,443,8728,8291,8729 protocol=tcp
/ip firewall filter add action=reject chain=input in-interface=sfp-sfpplus1 port=21,22,23,80,443,8728,8291,8729 protocol=tcp
/ip firewall mangle add action=change-mss chain=forward new-mss=clamp-to-pmtu out-interface=netmaker passthrough=yes protocol=tcp tcp-flags=syn
/ip firewall nat add action=masquerade chain=srcnat out-interface=sfp-sfpplus1
/ip firewall nat add action=masquerade chain=srcnat out-interface=ether1

# System Configuration
/system clock set time-zone-name=America/New_York
/system identity set name={hostname}
/system logging add action=remote topics=warning
/system logging add action=remote topics=critical
/system logging add action=remote topics=error
/system logging add action=remote topics=info
/system note set show-at-login=no

# User Management
/user add name=andrena_admin password="@ddition4lSupplyDepots358!" group=full

# Prometheus User
/user group add name=prometheus policy=ssh,read,api
/user add name=prometheus password="turk3yT@il22*" group=prometheus

# MAC Server Configuration
/tool mac-server set allowed-interface-list=LAN
/tool mac-server mac-winbox set allowed-interface-list=LAN

# ROM Monitor
/tool romon set enabled=yes

# Remove default admin user (do this last)
/user remove admin
"""

    return rsc_content

def get_rb5009_additional_params():
    """Get additional parameters required for RB5009 configuration"""
    print("\nRB5009 requires additional parameters:")
    
    netmaker_ip = input("Enter Netmaker IP address: ").strip()
    if not netmaker_ip:
        print("Netmaker IP is required for RB5009")
        return None
    
    netmaker_private_key = input("Enter Netmaker private key: ").strip()
    if not netmaker_private_key:
        print("Netmaker private key is required for RB5009")
        return None
    
    netmaker_public_key = input("Enter Netmaker public key: ").strip()
    if not netmaker_public_key:
        print("Netmaker public key is required for RB5009")
        return None
    
    vlan900_ip = input("Enter VLAN900 IP address (e.g., 192.168.1.1/24): ").strip()
    if not vlan900_ip:
        print("VLAN900 IP is required for RB5009")
        return None
    
    return {
        'netmaker_ip': netmaker_ip,
        'netmaker_private_key': netmaker_private_key,
        'netmaker_public_key': netmaker_public_key,
        'vlan900_ip': vlan900_ip
    }

def show_device_menu():
    """Display device selection menu"""
    print("\nSelect MikroTik device type:")
    print("1. netPower-IDF (16-port switch)")
    print("2. RB5009 (RouterBoard)")
    print("3. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-3): ").strip()
        if choice in ['1', '2', '3']:
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")

def main():
    """Main function"""
    print("MikroTik Configuration Generator")
    print("================================")
    
    # Device selection
    device_choice = show_device_menu()
    
    if device_choice == '3':
        print("Exiting...")
        sys.exit(0)
    
    # Get common parameters
    if len(sys.argv) == 3:
        ip_subnet = sys.argv[1]
        hostname = sys.argv[2]
    else:
        print(f"\nUsage: python3 {sys.argv[0]} IP/SUBNET HOSTNAME")
        print("Example: python3 generate_rsc.py 172.20.73.220/26 as1.mdf1.s0015.snan.tx")
        
        ip_subnet = input("\nEnter IP/Subnet (e.g., 172.20.73.220/26): ").strip()
        if not ip_subnet:
            print("IP/Subnet is required")
            sys.exit(1)
        
        hostname = input("Enter hostname (e.g., as1.mdf1.s0015.snan.tx): ").strip()
        if not hostname:
            print("Hostname is required")
            sys.exit(1)
    
    print(f"\nConfiguration Parameters:")
    print(f"IP/Subnet: {ip_subnet}")
    print(f"Hostname: {hostname}")
    print(f"Gateway: {calculate_gateway(ip_subnet)}")
    
    # Generate configuration based on device type
    if device_choice == '1':
        print(f"\nGenerating netPower-IDF configuration...")
        rsc_config = generate_idf_config(ip_subnet, hostname)
        device_type = "IDF"
    elif device_choice == '2':
        print(f"\nGenerating RB5009 configuration...")
        additional_params = get_rb5009_additional_params()
        if not additional_params:
            print("✗ Failed to get required parameters")
            sys.exit(1)
        
        rsc_config = generate_rb5009_config(
            ip_subnet, 
            hostname, 
            additional_params['netmaker_ip'],
            additional_params['netmaker_private_key'],
            additional_params['netmaker_public_key'],
            additional_params['vlan900_ip']
        )
        device_type = "RB5009"
    
    if not rsc_config:
        print("✗ Failed to generate RSC configuration")
        sys.exit(1)
    
    # Create filename from hostname and device type
    safe_hostname = hostname.replace('.', '_')
    rsc_filename = f"{safe_hostname}_{device_type}_config.rsc"
    
    # Save RSC file
    try:
        with open(rsc_filename, 'w') as f:
            f.write(rsc_config)
        
        print(f"\n✓ RSC configuration file generated: {rsc_filename}")
        print(f"\nNext steps:")
        print(f"1. Set admin password on device:")
        print(f"   ssh admin@192.168.88.1")
        print(f"   # Set password: @ddition4lSupplyDepots358!")
        print(f"")
        print(f"2. Copy RSC file to device:")
        print(f"   scp {rsc_filename} admin@192.168.88.1:/")
        print(f"")
        print(f"3. Import configuration:")
        print(f"   ssh admin@192.168.88.1")
        print(f"   /import {rsc_filename}")
        print(f"")
        print(f"4. Verify with new credentials:")
        print(f"   ssh andrena_admin@{ip_subnet.split('/')[0]}")
        print(f"   # Password: @ddition4lSupplyDepots358!")
        
    except Exception as e:
        print(f"✗ Error writing RSC file: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()