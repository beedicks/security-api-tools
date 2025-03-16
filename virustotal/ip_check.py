import requests

# Replace with your VirusTotal API key
API_KEY = "your_api_key"

def check_ip(ip_address):
    url = f"https://www.virustotal.com/api/v3/ip_addresses/{ip_address}"
    headers = {"x-apikey": API_KEY}
    
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        result = response.json()
        print("VirusTotal Report:")
        print(result)  # Print full response
    else:
        print(f"Error {response.status_code}: {response.text}")

# Prompt user to enter IP address
ip_to_check = input("Enter an IP address to check: ")
check_ip(ip_to_check)