import time

class ARPTable:
    def __init__(self):
        self.table = {}

    def add_entry(self, ip, mac):
        self.table[ip] = mac

class ARPProtocol:
    def __init__(self, arp_table):
        self.arp_table = arp_table

    def send_request(self, ip_address):
        print(f"Sending ARP request for IP: {ip_address}")
        time.sleep(1)
        if ip_address in self.arp_table.table:
            mac = self.arp_table.table[ip_address]
            print(f"Received ARP response: IP: {ip_address}, MAC: {mac}")
        else:
            print("No response received. IP address not found.")

class RARPProtocol:
    def __init__(self, arp_table):
        self.arp_table = arp_table

    def send_request(self, mac_address):
        print(f"Sending RARP request for MAC: {mac_address}")
        time.sleep(1)
        for ip, mac in self.arp_table.table.items():
            if mac.lower() == mac_address.lower():
                print(f"Received RARP response: MAC: {mac_address}, IP: {ip}")
                return
        print("No response received. MAC address not found.")

def main():
    arp_table = ARPTable()
    arp_table.add_entry("192.168.1.1", "00:11:22:33:44:55")
    arp_table.add_entry("192.168.1.2", "AA:BB:CC:DD:EE:FF")
    arp_protocol = ARPProtocol(arp_table)
    rarp_protocol = RARPProtocol(arp_table)
    print("\n--- ARP Simulation ---")
    arp_protocol.send_request("192.168.1.1")
    arp_protocol.send_request("192.168.1.3")
    print("\n--- RARP Simulation ---")
    rarp_protocol.send_request("00:11:22:33:44:55")
    rarp_protocol.send_request("FF:EE:DD:CC:BB:AA")

if __name__ == "__main__":
    main()
