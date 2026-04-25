from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet import ethernet, ipv4, tcp, udp, icmp

log = core.getLogger()

class PacketLogger(object):
    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)

    def _handle_PacketIn(self, event):
        packet = event.parsed

        eth = packet.find('ethernet')
        ip = packet.find('ipv4')
        tcp_pkt = packet.find('tcp')
        udp_pkt = packet.find('udp')
        icmp_pkt = packet.find('icmp')

        protocol = "UNKNOWN"
        if tcp_pkt:
            protocol = "TCP"
        elif udp_pkt:
            protocol = "UDP"
        elif icmp_pkt:
            protocol = "ICMP"

        src_mac = eth.src if eth else "-"
        dst_mac = eth.dst if eth else "-"
        src_ip = ip.srcip if ip else "-"
        dst_ip = ip.dstip if ip else "-"

        msg = f"{src_mac} -> {dst_mac} | {src_ip} -> {dst_ip} | {protocol}"
        
        log.info(msg)

        # Save to file
        with open("packet_logs.txt", "a") as f:
            f.write(msg + "\n")

def launch():
    def start_switch(event):
        PacketLogger(event.connection)
    core.openflow.addListenerByName("ConnectionUp", start_switch)
