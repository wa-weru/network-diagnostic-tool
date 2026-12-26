"""Basic hostname DNS and TCP connectivity checks."""
import socket
from datetime import datetime

def check_dns(host):
    try:
        results = socket.getaddrinfo(host, None)
        return sorted({item[4][0] for item in results}), None
    except socket.gaierror as exc:
        return [], str(exc)

def check_tcp(host, port=443, timeout=3):
    try:
        with socket.create_connection((host, port), timeout=timeout):
            return True, f"Connection to {host}:{port} succeeded."
    except (socket.timeout, OSError) as exc:
        return False, f"Connection to {host}:{port} failed: {exc}"

def main():
    print("=" * 54)
    print("          BASIC NETWORK DIAGNOSTIC TOOL")
    print("=" * 54)
    print(f"Started: {datetime.now():%Y-%m-%d %H:%M:%S}")
    host = input("Enter a hostname to test (e.g. example.com): ").strip()
    if not host:
        print("No hostname entered. Exiting.")
        return

    print("\n[1] DNS lookup")
    addresses, error = check_dns(host)
    if error:
        print(f"DNS lookup failed: {error}")
    else:
        print("DNS lookup successful.")
        for address in addresses:
            print(f"  - {address}")

    print("\n[2] TCP connectivity test (port 443)")
    success, message = check_tcp(host)
    print(("SUCCESS: " if success else "CHECK: ") + message)

    print("\n[3] Summary")
    if addresses and success:
        print("DNS and TCP connectivity both worked for this test.")
    elif addresses:
        print("DNS worked, but the TCP connection did not. Check firewall,")
        print("network restrictions, the host, or the selected port.")
    else:
        print("DNS did not resolve. Check the hostname and DNS settings.")
    print("\nEducational tool only; it does not change network settings.")

if __name__ == "__main__":
    main()
