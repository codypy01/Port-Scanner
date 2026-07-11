import socket
import threading
import ipaddress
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

def scan_port(ip, port):
    s = socket.socket()
    s.settimeout(1.0)

    result = s.connect_ex((ip, port))


    if result == 0:
        banner = banner_grab(ip, port)
       

        service = services.get(port, "Unknown")
        output = f"{ip:<15}{'OPEN':<6}{port:<5} {service:<10}{Fore.YELLOW}{banner}{Style.RESET_ALL}"
        print(output)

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


def save_result(result):
    with open("results.txt", "a") as file:
        file.write(result + "\n")


def start_scan_thread(ip, port):
    thread = threading.Thread(target=scan_port, args=(ip, port))
    thread.start()
    threads.append(thread)


ip = input("ip: ")
ports = input("ports: ")


ip_list = []
port_list = []



if "/" in ip:
    network = ipaddress.ip_network(ip)
        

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


for ip in ip_list:
    for port in port_list:
        start_scan_thread(ip, port)

for thread in threads:
    thread.join()