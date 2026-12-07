# Week 07 — Reconnaissance and local service detection

The [original local exercise](evidence.txt) is preserved. The [new Python-Nmap terminal output](nmap-evidence.txt) records the assistant-run service detection on 7 December 2026.

## Scope and setup

The script starts a disposable HTTP service on an OS-assigned TCP port at 127.0.0.1. It checks only that listener and shuts it down in a finally block. There is no option to supply a remote host or port range. The direct HTTP check also bypasses proxy configuration. No vulnerability scripts, exploit attempts, or public service scans were run.

Install the official Windows Nmap executable separately from the Python wrapper. On this machine, the Authenticode signature on the Nmap 7.993 installer validated as Nmap Software LLC. Add the install folder to the current terminal's PATH if needed. The lab uses a TCP connect scan, which works for this loopback check without raw-packet capture. [Nmap download](https://nmap.org/download.html) · [Nmap Windows installation and loopback notes](https://nmap.org/book/inst-windows.html)

From the portfolio root, with the project's virtual environment active:

    python -m pip install python-nmap
    nmap --version
    python Week_07/lab.py --nmap

## Recorded local result

| Check | Result |
|---|---|
| Training listener | 127.0.0.1:55013 |
| Direct HTTP observation | HEAD returned HTTP 200, text/plain, and the banner BaseHTTP/0.6 Python/3.12.10 |
| Python-Nmap observation | Nmap 7.993 reported TCP 55013 open, service http, product BaseHTTPServer, version 0.6 and extra information Python 3.12.10 |
| Shutdown check | A direct TCP connection to the same port failed after the script exited |

The installed Nmap reported an Npcap compatibility warning and fell back to connect mode. The loopback service detection still completed. The open state shows that the single port accepted connections during the run. Product and version labels are fingerprinting observations and can be wrong if a banner is spoofed or a probe is inconclusive. The result says nothing about other ports, remote reachability or whether the service has a vulnerability. A first run identified the service but logged a connection reset when a probe disconnected. The revised handler records that as a client disconnect, and the linked transcript is from the successful repeat run.

## Public IP metadata and registration

The worksheet's IP metadata example uses a public IP information API. A public DNS answer identifies addresses returned for the queried name at that moment. An IP metadata service may associate an address with an ASN, network operator and approximate location. These fields can describe a CDN edge or shared infrastructure. They give limited evidence about the domain operator or the physical location of an origin server.

For authoritative registration, look up the domain at the domain registry or registrar and the IP address at the appropriate Regional Internet Registry using WHOIS or RDAP. The domain registrant and the holder of an IP allocation are different roles. Registry records can be redacted or describe an upstream allocation instead of the end customer. [ICANN registration data lookup](https://lookup.icann.org/en) · [ARIN RDAP](https://www.arin.net/resources/registry/whois/rdap/)

### Recorded passive lookup ? 7 December 2026, 04:10 UTC

Scope was the user-approved documentation domain example.com. A Python HTTPS request to Google Public DNS returned two A records, each with a 300-second TTL. The worksheet's ipapi.co service reset both connections, so the public ASN and route data below come from IPinfo. Separate Python HTTPS requests to ARIN RDAP returned HTTP 200 for both addresses. [DNS response](https://dns.google/resolve?name=example.com&type=A)

| DNS A record | Published IP metadata | Authoritative IP allocation |
|---|---|---|
| 104.20.23.154 | AS13335, Cloudflare, Inc. BGP prefix 104.20.16.0/20. [IPinfo](https://ipinfo.io/ips/104.20.23.0/24) | CLOUDFLARENET, active direct allocation 104.16.0.0/12, handle NET-104-16-0-0-1. [ARIN RDAP](https://rdap.arin.net/registry/ip/104.20.23.154) |
| 172.66.147.243 | AS13335, Cloudflare, Inc. BGP prefix 172.66.144.0/20. [IPinfo](https://ipinfo.io/ips/172.66.147.0/24) | CLOUDFLARENET, active direct allocation 172.64.0.0/13, handle NET-172-64-0-0-1. [ARIN RDAP](https://rdap.arin.net/registry/ip/172.66.147.243) |

The domain registry RDAP request timed out. IANA independently confirms that example.com is reserved for documentation and is unavailable for ordinary registration or transfer. The ARIN records identify the IP allocations, while IANA explains the domain's status. The BGP prefixes and ARIN allocations differ because routing announcements and registration boundaries answer different questions. These observations support a Cloudflare network association. The exercise produced no verified origin location. [IANA example domains](https://www.iana.org/help/example-domains)

Only the public DNS, metadata and registry providers were queried. The domain and its returned IP addresses were not scanned or probed.

## Personal reflection

I reviewed the Nmap evidence and ran the local exercise myself. The linked terminal transcript is from the assistant-run check.

In the recorded IP lookup, IPinfo had data when ipapi.co did not respond. That made IPinfo useful as a fallback. I would still check the allocation against ARIN, because an available metadata service cannot establish who registered the domain.
