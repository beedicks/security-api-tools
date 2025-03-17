import requests
import json
import os
from datetime import datetime

# User enters VT API key #
def get_api_key():
    return input("Enter your VirusTotal API key: ")

# Check file hash #
def check_hash(hash_value, api_key):
    url = f"https://www.virustotal.com/api/v3/files/{hash_value}"
    headers = {"x-apikey": api_key}
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        result = response.json()
        stats = result.get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
        print(f"Hash information: {hash_value}")
        print(f"Malicious detections: {stats.get('malicious', 0)}")
        return result
    else:
        print(f"Error {response.status_code}: {response.text}")
        return None

# Check IP address #
def check_ip(ip_address, api_key):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {"x-apikey": api_key}
    
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        result = response.json()
        stats = result.get("data", {}).get("attributes", {}).get("last_analysis_stats", {})
        print(f"IP information: {ip_address}")
        print(f"Malicious detections: {stats.get('malicious', 0)}")
        return result
    else:
        print(f"Error {response.status_code}: {response.text}")
        return None

# Extract only malicious results #
def extract_malicious_data(data):
    simplified_data = {}
    
    attributes = data.get("data", {}).get("attributes", {})
    
    simplified_data["stats"] = attributes.get("last_analysis_stats", {})
    
    malicious_engines = {}
    last_analysis_results = attributes.get("last_analysis_results", {})
    
    for engine, result in last_analysis_results.items():
        if result.get("category") == "malicious":
            malicious_engines[engine] = result.get("result", "")
    
    simplified_data["malicious_engines"] = malicious_engines
    
    return simplified_data

# Dump results to JSON #
def dump_to_json(data, identifier, check_type):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"virustotal_{check_type}_{identifier}_{timestamp}.json"
    
    malicious_data = extract_malicious_data(data)
    
    with open(filename, 'w') as f:
        json.dump(malicious_data, f, indent=4)
    
    print(f"Saved to {os.path.abspath(filename)}")

def main():
    # Get API key #
    api_key = get_api_key()
    
    while True:
        # Menu output #
        print("\nWhat would you like to check?")
        print("1. File Hash")
        print("2. IP Address")
        print("3. Both")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            hash_to_check = input("Enter file hash in MD5, SHA1, or SHA256 format: ")
            result = check_hash(hash_to_check, api_key)
            if result:
                dump_to_json(result, hash_to_check, "hash")
        
        elif choice == '2':
            ip_to_check = input("Enter an IP address to check: ")
            result = check_ip(ip_to_check, api_key)
            if result:
                dump_to_json(result, ip_to_check, "ip")
        
        elif choice == '3':
            hash_to_check = input("Enter file hash (MD5, SHA1, SHA256): ")
            hash_result = check_hash(hash_to_check, api_key)
            
            ip_to_check = input("Enter an IP address to check: ")
            ip_result = check_ip(ip_to_check, api_key)
            
            if hash_result:
                dump_to_json(hash_result, hash_to_check, "hash")
            if ip_result:
                dump_to_json(ip_result, ip_to_check, "ip")
        
        elif choice == '4':
            print("Exiting...")
            break
        
        else:
            print("Invalid selection.")

if __name__ == "__main__":
    main()