import requests

url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    print("Successfully connected to NVD API")
    print("Total CVEs Retrieved:",
          len(data.get("vulnerabilities", [])))

    latest_cve = data["vulnerabilities"][-1]["cve"]

    print("\nSample CVE:")
    print("CVE ID:", latest_cve["id"])
    print("Published:", latest_cve["published"])

else:
    print("API Request Failed")