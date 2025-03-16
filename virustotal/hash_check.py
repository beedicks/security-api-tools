import requests

# Replace with your VirusTotal API key
API_KEY = "your_api_key"

def check_hash(hash_value):
    url = f"https://www.virustotal.com/api/v3/files/{hash_value}"
    headers = {"x-apikey": API_KEY}
    
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        result = response.json()
        print("VirusTotal Report:")
        print(result)  # Print full response
    else:
        print(f"Error {response.status_code}: {response.text}")

# Prompt user for hash input and check the hash
hash_to_check = input("Enter file hash (MD5, SHA1, SHA256): ")
check_hash(hash_to_check)
