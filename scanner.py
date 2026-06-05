import socket
import json
from threading import Thread
from queue import Queue

target = input("Enter Target IP: ")

print(f"\nScanning Target: {target}\n")

queue = Queue()

open_ports = []

vulnerabilities = []

vulnerable_ports = {
    21: "FTP may allow anonymous login",
    23: "Telnet is insecure",
    25: "SMTP may be vulnerable to spam relay",
    445: "SMB port exposed",
    3389: "Remote Desktop exposed"
}

def scan(port):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    socket.setdefaulttimeout(0.1)

    result = s.connect_ex((target, port))

    if result == 0:

        try:
            service = socket.getservbyport(port)
        except:
            service = "Unknown"

        open_ports.append({
            "port": port,
            "service": service
        })

        print(f"[OPEN] Port {port} -> {service}")

        if port in vulnerable_ports:

            warning = vulnerable_ports[port]

            vulnerabilities.append({
                "port": port,
                "warning": warning
            })

            print(f"[WARNING] {warning}")

    s.close()

def worker():

    while not queue.empty():

        port = queue.get()

        scan(port)

        queue.task_done()

for port in range(1, 500):
    queue.put(port)

for thread in range(50):

    t = Thread(target=worker)

    t.daemon = True

    t.start()

queue.join()

report = {
    "target": target,
    "open_ports": open_ports,
    "vulnerabilities": vulnerabilities
}

with open("report.json", "w") as file:

    json.dump(report, file, indent=4)

print("\nScan Completed")

print(f"Total Open Ports Found: {len(open_ports)}")

print("\nReport saved as report.json")