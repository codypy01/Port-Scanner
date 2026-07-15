# Port Scanner

A lightweight, multi-threaded TCP/UDP port scanner written in Python for educational purposes and authorized security testing.

## Features

- TCP port scanning
- UDP port scanning
- Banner grabbing
- Multi-threaded scanning
- Scan multiple IP addresses
- CIDR network scanning
- Scan port ranges
- Scan custom ports
- Save results to a file
- Colored terminal output
- Default common ports scan

## Project Structure

```
Port-Scanner/
├── main.py
├── README.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## Installation

1. Clone the repository

```bash
git clone https://github.com/codypy01/Port-Scanner.git

```

2. Navigate to the project directory

```bash
cd Port-Scanner

```

3. Install the required dependency

```bash
pip install -r requirements.txt

```
## Usage

The following examples demonstrate the most common usage scenarios.

Scan common TCP ports:

```bash

python main.py -i 192.168.1.1
```

Scan a specific port:

```bash
python main.py -i 192.168.1.1 -p 80

```

Scan a port range:

```bash
python main.py -i 192.168.1.1 -p 20-100

```

Scan multiple ports:

```bash
python main.py -i 192.168.1.1 -p 22,80,443

```

Scan multiple hosts:

```bash
python main.py -i 192.168.1.1,192.168.1.10

```

Scan a subnet:

```bash
python main.py -i 192.168.1.0/24

```

Perform a UDP scan:

```bash
python main.py -i 192.168.1.1 --udp

```

Save the results to a file:

```bash
python main.py -i 192.168.1.1 -o results.txt

```
## License

This project is licensed under the MIT License.
See the LICENSE file for more information.

## Author

Developed by **codypy01**

GitHub Profile: https://github.com/codypy01

---

## Disclaimer

This project is intended for educational purposes and authorized security testing only.

Do not use this tool against systems or networks without explicit permission. The author is not responsible for any misuse or damage caused by this software.