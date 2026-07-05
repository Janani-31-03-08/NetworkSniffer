from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP

def packet_callback(packet):
    print("=" * 60)

    if packet.haslayer(IP):
        print(f"Source IP      : {packet[IP].src}")
        print(f"Destination IP : {packet[IP].dst}")

        if packet.haslayer(TCP):
            print("Protocol       : TCP")
            print(f"Source Port    : {packet[TCP].sport}")
            print(f"Destination Port: {packet[TCP].dport}")

        elif packet.haslayer(UDP):
            print("Protocol       : UDP")
            print(f"Source Port    : {packet[UDP].sport}")
            print(f"Destination Port: {packet[UDP].dport}")

        elif packet.haslayer(ICMP):
            print("Protocol       : ICMP")

        else:
            print("Protocol       : Other")

        if packet.haslayer("Raw"):
            try:
                payload = packet["Raw"].load.decode(errors="ignore")
                print(f"Payload        : {payload[:100]}")
            except:
                print("Payload        : Binary Data")

print("Starting Network Sniffer...")
print("Capturing 20 packets...\n")

sniff(prn=packet_callback, count=20)

print("\nCapture Completed!")
