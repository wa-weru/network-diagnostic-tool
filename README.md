# Network Diagnostic Tool

A Python-based network troubleshooting tool designed to perform basic network diagnostics and help identify common connectivity issues.

## Overview

This project demonstrates practical Python programming and foundational networking concepts. It provides simple diagnostic checks that can help users understand whether a domain can be resolved and whether a secure connection can be established.

## Features

- **DNS Lookup:** Resolves a domain name into its associated IP addresses.
- **HTTPS Connectivity Test:** Checks whether a TCP connection can be established on port 443.
- **Diagnostic Summary:** Displays the results of the checks.
- **Timestamp:** Records when the diagnostic test was performed.

## Technologies Used

- Python 3
- Socket Programming
- DNS Resolution
- TCP/IP Networking

## Requirements

- Python 3.12 or compatible version
- Internet connection

## How to Run

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Open a terminal in the project folder.
4. Run:

```bash
py network_diagnostic.py
```

5. Enter a domain name when prompted, for example:

```text
example.com
```

## Learning Objectives

This project was developed to strengthen practical understanding of:

- Python scripting
- Network troubleshooting
- DNS resolution
- TCP connectivity
- Basic diagnostic reporting

## Current Limitations

- Tests TCP connectivity on port 443 only.
- Requires an active internet connection.
- Does not perform a full network security assessment.
- Results may be affected by firewalls or network restrictions.

## Future Improvements

- Add configurable port testing.
- Include response-time measurements.
- Improve error handling and reporting.
- Add automated tests.
- Introduce a more detailed diagnostic report.

## Author

**wa-weru**

Aspiring IT professional interested in IT support, networking, Python, and artificial intelligence.
