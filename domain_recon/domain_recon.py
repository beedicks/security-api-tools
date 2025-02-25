import whois
import json
import shodan
import socket

class WhoisInfo:
    # Input domain and API key #
    def __init__(self, domain, shodan_api_key):
        self.domain = domain
        self.shodan_api_key = shodan_api_key
        self.data = self.get_whois_data()
        self.shodan_data = self.get_shodan_data()

    # Fetch WHOIS data for domain #
    def get_whois_data(self):
        try:
            return whois.whois(self.domain)
        except Exception as x:
            print(f"Error retrieving WHOIS data: {x}")
            return None

    # Fetch Shodan data for domain #
    def get_shodan_data(self):
        try:
            api = shodan.Shodan(self.shodan_api_key)
            # Resolve the domain to an IP address using socket #
            ip = socket.gethostbyname(self.domain)
            # Get Shodan host information for the IP #
            shodan_info = api.host(ip)
            return shodan_info
        except shodan.APIError as e:
            print(f"Shodan Error: {e}")
            return None
        except Exception as x:
            print(f"Error retrieving Shodan data: {x}")
            return None

    # Parse and format data #
    def parse_data(self):
        if self.data:
            parsed_data = {
                "domain_name": self.data.domain_name,
                "registrar": self.data.registrar,
                "creation_date": str(self.data.creation_date),
                "expiration_date": str(self.data.expiration_date),
                "name_servers": self.data.name_servers,
                "status": self.data.status,
            }
            if self.shodan_data:
                parsed_data["shodan"] = {
                    "ip": self.shodan_data.get("ip_str", "N/A"),
                    "ports": self.shodan_data.get("ports", "N/A"),
                    "hostnames": self.shodan_data.get("hostnames", "N/A"),
                    "org": self.shodan_data.get("org", "N/A"),
                    "os": self.shodan_data.get("os", "N/A"),
                    "vulnerabilities": self.shodan_data.get("vulns", "N/A"),
                }
            return parsed_data
        return {}

    # Dump WHOIS and Shodan data to JSON #
    def export_to_json(self, filename="whois_shodan_data.json"):
        parsed_data = self.parse_data()
        try:
            with open(filename, "w") as file:
                json.dump(parsed_data, file, indent=4)
            print(f"Data saved to {filename}")
        except Exception as x:
            print(f"Error writing to JSON: {x}")

# Main block if executing directly #
if __name__ == "__main__":
    # Input domain and Shodan API key #
    domain = input("Please enter the target domain: ")
    shodan_api_key = input("Please enter your Shodan API key: ")

    # Fetch WHOIS and Shodan data #
    whois_info = WhoisInfo(domain, shodan_api_key)
    whois_info.export_to_json()
