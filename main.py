import socket
import threading
import ipaddress
import argparse
from colorama import Fore, Style, init

init(autoreset=True)


services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    445: "SMB",
    139: "SMB",
    3306: "MYSQL",
    3389: "RDP",
    8080: "HTTP-ALT"
}

common_ports = [
    21, 22, 23, 25,
    53, 80, 110, 143,
    443, 445, 3306,
    3389, 8080
]

parser = argparse.ArgumentParser()

parser.add_argument("-i", "--ip", required=True, help="Target IP address")
parser.add_argument("-p", "--ports", default="", help="Target ports")
parser.add_argument("-o", "--output", help="Save results to file")
parser.add_argument("--tcp", action="store_true", help="TCP scan")
parser.add_argument("--udp", action="store_true", help="UDP scan")

args = parser.parse_args()



def scan_port(ip, port):
    s = socket.socket()
    s.settimeout(1.0)

    result = s.connect_ex((ip, port))


    if result == 0:
        banner = banner_grab(ip, port)
       

        service = services.get(port, "Unknown")
        output = f"{ip:<15}{'OPEN':<6}{port:<5} {service:<10}{Fore.YELLOW}{banner}{Style.RESET_ALL}"
        print(output)

    
        if output_file:
            save_result(output, output_file)

    s.close()


def banner_grab(ip, port):
    s = socket.socket()
    s.settimeout(2)

    try:
        s.connect((ip, port))

        banner = s.recv(1024)

        return banner.decode(errors="ignore").strip()


    except Exception:
        return ""

    finally:
        s.close()


def save_result(result, filename):
    with open(filename, "a") as file:
        file.write(result + "\n")


def start_scan_thread(ip, port):
    if tcp_scan:
        thread = threading.Thread(target=scan_tcp, args=(ip, port))
        thread.start()
        threads.append(thread)
    elif udp_scan:
        thread = threading.Thread(target=scan_udp, args=(ip, port))
        thread.start()
        threads.append(thread)


def scan_tcp(ip, port):
    pass


def scan_udp(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.settimeout(1)
    try:
        s.sendto(b"", (ip, port))
        s.recvfrom(1024)

        output = f"{ip:<15}{'OPEN':<6}{port:<6} {'UDP':<12}"
        print(output)

        if output_file:
            save_result(output, output_file)

    except socket.timeout:
        pass

    except Exception:
        pass

    finally:
        s.close()


ip = args.ip
ports = args.ports
output_file = args.output

tcp_scan = args.tcp
udp_scan = args.udp

if not tcp_scan and not udp_scan:
    tcp_scan = True

ip_list = []
port_list = []



if "/" in ip:
    network = ipaddress.ip_network(ip, strict=False)
        

    for host in network.hosts():
        ip_list.append(str(host))
        

elif "," in ip:
    for host in ip.split(","):
        ip_list.append(host.strip())

else:
    ip_list.append(ip)


threads = []

if ports == "":
    for port in common_ports:
        port_list.append(port)

elif "-" in ports:
    start_port, end_port = ports.split("-")
    for port in range(int(start_port), int(end_port) + 1):
        port_list.append(port)

elif "," in ports:
    for port in ports.split(","):
        port_list.append(int(port.strip()))

else:
    port = int(ports)
    port_list.append(int(ports))

print(f"{'IP':<15}{'STATE':<6}{'PORT':<6}{'SERVICE':<12}BANNER")
print("-" * 80)


for ip in ip_list:
    for port in port_list:
        start_scan_thread(ip, port)

for thread in threads:
    thread.join()