import nmap

scanner = nmap.PortScanner()

target = input("Enter Target IP: ")

print(f"\nScanning {target} with Nmap...\n")

scanner.scan(target, '1-500')

for host in scanner.all_hosts():

    print(f"Host: {host}")

    for protocol in scanner[host].all_protocols():

        ports = scanner[host][protocol].keys()

        for port in ports:

            state = scanner[host][protocol][port]['state']

            print(f"Port {port}: {state}")