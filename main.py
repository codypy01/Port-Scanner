import socket
import threading



services = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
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
    s.settimeout(0.5)

    result = s.connect_ex((ip, port))


    if result == 0:
        service = services.get(port, "Unknown")
        print(f"{'OPEN':<6} {port:<5} {service}")


    s.close()


def start_scan_thread(ip, port):
    thread = threading.Thread(target=scan_port, args=(ip, port))
    thread.start()
    threads.append(thread)


ip = input("ip: ")
ports = input("ports: ")

threads = []

if ports == "":
    for port in common_ports:
        start_scan_thread(ip, port)

elif "-" in ports:
    start_port, end_port = ports.split("-")
    for port in range(int(start_port), int(end_port) + 1 ):
        start_scan_thread(ip, port)

elif "," in ports:
    port_list = ports.split(",")
    for port in port_list:
        port = int(port)
        start_scan_thread(ip, port)

else:
    port = int(ports)
    start_scan_thread(ip, port)


for thread in threads:
    thread.join()
#az inza

print("hiiiiiiiii")