import nmap
import json


# User enters target IP #
def get_ip():
    ip_address = input("Enter the IP address to scan: ")
    return ip_address


# Check if the host is reachable using Nmap's ping scan (-sn) #
def check_host(ip_address):
    nm = nmap.PortScanner()
    try:
        print(f"Checking if {ip_address} is reachable...")
        scan_result = nm.scan(hosts=ip_address, arguments="-sn")
        if ip_address in scan_result["scan"]:
            print(f"{ip_address} is reachable.")
            return True
        else:
            print(f"{ip_address} is unreachable.")
            return False
    except Exception as x:
        print(f"Error checking host: {x}")
        return False


# Scan ports with TCP Connect Scan (-sT) and SYN Scan (-sS) #
def scan_ports(ip_address):
    print("Scanning ports...")
    all_open_ports = []
    nm = nmap.PortScanner()

    try:
        # Perform TCP Connect Scan (-sT)
        print("Running TCP Connect scan (-sT)...")
        tcp_scan_result = nm.scan(hosts=ip_address, arguments="-sT")
        all_open_ports.extend(parse_nmap_results(tcp_scan_result))

        # Perform SYN Scan (-sS)
        print("Running SYN Scan (-sS)...")
        syn_scan_result = nm.scan(hosts=ip_address, arguments="-sS")
        all_open_ports.extend(parse_nmap_results(syn_scan_result))

    except Exception as x:
        print(f"Error during scan: {x}")
        return None

    return all_open_ports


# Parse the Nmap scan results and return open ports #
def parse_nmap_results(scan_result):
    open_ports = []
    if scan_result:
        for host, details in scan_result["scan"].items():
            if "tcp" in details:
                ports = details["tcp"]
                for port_number, port_info in ports.items():
                    if port_info["state"] == "open":
                        service_name = port_info.get("name", "unknown")
                        open_ports.append({"port": port_number, "service": service_name})
    return open_ports


# Dump to JSON file #
def output_json(ip_address, scan_results):
    file_name = f"{ip_address}_scan_results.json"
    try:
        with open(file_name, 'w') as json_file:
            json.dump({"ip_address": ip_address, "open_ports": scan_results}, json_file, indent=4)
        print(f"Results saved to {file_name}")
    except Exception as x:
        print(f"Error writing to file: {x}")


# Main block execution if running directly #
if __name__ == "__main__":
    input_ip = get_ip()
    if check_host(input_ip):
        scan_results = scan_ports(input_ip)
        if scan_results:
            print("Open ports detected:")
            for entry in scan_results:
                print(f"Port {entry['port']} - Service: {entry['service']}")
            output_json(input_ip, scan_results)
        else:
            print("No open ports detected.")
    else:
        print("Scan aborted.")
