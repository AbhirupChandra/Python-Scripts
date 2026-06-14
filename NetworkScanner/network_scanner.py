import scapy.all as scapy

def scan(ip):
	#scapy.arping(ip)
	arp_request = scapy.ARP(pdst=ip)
	#arp_request.show()
	print("------------------------------")
	#arp_request.pdst = ip
	#print(arp_request.summary())
	#scapy.ls(scapy.ARP())
	broadcast = scapy.Ether(dst="ff:ff:ff:ff:ff:ff")
	#broadcast.show()
	print("------------------------------")
	#scapy.ls(scapy.Ether())
	#print(broadcast.summary())
	arp_request_broadcast = broadcast/arp_request
	#print(arp_request_broadcast.summary())
	print("------------------------------")
	#arp_request_broadcast.show()
	
	#Send to IP and wait for response
	#scapy.srp returns two lists
	#answered, unanswered = scapy.srp(arp_request_broadcast, timeout=1)
	#answered = scapy.srp(arp_request_broadcast, timeout=1)[0]
	answered = scapy.srp(arp_request_broadcast, verbose=False, timeout=1)[0]
	
	#print(answered.summary())
	
	print("IP\t\t\tMAC Address\n")
	for element in answered:
		print(element[1].psrc + "\t\t" + element[1].hwsrc)
		#print(element[1].hwsrc)
		print('----------------------------------------------------------------')
	
	
	
scan("192.168.0.1/24")

