from scapy.all import sniff, IP, TCP, UDP, ICMP

def packet_callback(packet):
    if packet.haslayer(IP):
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        protocol = packet[IP].proto
        print("\n--------------------------------")
        print("Packet Captured")
        print("Source IP       :", ip_src)
        print("Destination IP  :", ip_dst)
        print("Protocol number :", protocol)
        if packet.haslayer(TCP):
            print("Protocol Type   : TCP")
            print("Source Port     :", packet[TCP].sport)
            print("Destination Port:", packet[TCP].dport)
        elif packet.haslayer(UDP):
            print("Protocol Type   : UDP")
            print("Source Port     :", packet[UDP].sport)
            print("Destination Port:", packet[UDP].dport)
        elif packet.haslayer(ICMP):
            print("Protocol Type   : ICMP")

if __name__ == "__main__":
    print("Starting packet capture... Press Ctrl+C to stop.")
    sniff(filter="ip", prn=packet_callback, store=False)
