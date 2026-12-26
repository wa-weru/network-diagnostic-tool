# Basic Network Diagnostic Tool

A beginner Python command-line project for practising IT support and networking fundamentals.

## Features
- Looks up a hostname using DNS.
- Displays IP addresses returned by DNS.
- Tests whether a TCP connection can be opened to the hostname on port 443.
- Prints a basic troubleshooting summary.

## Requirements
- Python 3.8 or newer
- No third-party packages

## Run
```bash
python network_diagnostic.py
```
Enter a hostname such as `example.com` when prompted.

## Concepts practised
DNS resolution, IP addresses, TCP connections, ports, functions and exception handling.

## Limitations
This is an educational tool, not a full diagnostic suite. A failed connection alone does not identify the cause. Results depend on network, firewall, DNS settings and target availability. It does not modify settings or scan devices.

## Possible improvements
- Allow the user to choose a port.
- Save results to a report.
- Add automated tests.
- Build a graphical interface.
