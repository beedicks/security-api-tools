# Security API Tools

[![Python checks](https://github.com/beedicks/security-api-tools/actions/workflows/python-check.yml/badge.svg)](https://github.com/beedicks/security-api-tools/actions/workflows/python-check.yml) ![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)

Five Python tools for everyday security checks. They use public threat-intelligence APIs and turn the results into reports someone can act on.

| Tool | What it does | Output |
|---|---|---|
| [`breach_briefing/`](breach_briefing) | Pulls recent data breaches from the Have I Been Pwned API and builds a dated threat briefing | PDF |
| [`virustotal/`](virustotal) | Checks file hashes (MD5, SHA1, SHA256) and IP addresses against VirusTotal | JSON + console summary |
| [`nmap_scanner/`](nmap_scanner) | Checks whether a host is reachable and scans its ports with Nmap | JSON |
| [`domain_recon/`](domain_recon) | Combines WHOIS registration data with Shodan host intelligence for a domain | JSON |
| [`metadata_extractor/`](metadata_extractor) | Extracts author, dates and other hidden metadata from PDF and DOCX files | JSON |

## Setup

```bash
pip install -r requirements.txt
```

### Breach briefing

```bash
python breach_briefing/breach_briefing.py
```

Set the `User-Agent` value in the script (`YOUR_APP_NAME`) to your own app name; the HIBP API requires one.

### VirusTotal lookup

```bash
python virustotal/virustotal_lookup.py
```

You'll be asked for your [VirusTotal API key](https://www.virustotal.com/gui/my-apikey) when it starts. The key is never saved to disk. The two smaller scripts in the same folder are the first prototypes; to use them, replace `your_api_key` with your key.

### Nmap scanner

Needs [Nmap](https://nmap.org/download) installed.

```bash
python nmap_scanner/nmap_scanner.py
```

### Domain recon

```bash
python domain_recon/domain_recon.py
```

You'll be asked for a domain and your [Shodan API key](https://account.shodan.io/).

### Metadata extractor

```bash
python metadata_extractor/metadata_extractor.py
```

Enter the path to a PDF or DOCX file. The metadata is printed and saved as JSON.

## About

Developed by Brian Dixon for Programming for Cybersecurity (CIS 226), Spring 2025.
