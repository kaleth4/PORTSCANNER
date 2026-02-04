import nmap

def scan_ports(ip):
    scanner = nmap.PortScanner()
    scanner.scan(ip, arguments='-sS -T4 -Pn')
    result = {}
    for host in scanner.all_hosts():
        result[host] = scanner[host].all_protocols()
        for proto in result[host]:
            result[host] = scanner[host][proto].keys()
    return scanner[ip]