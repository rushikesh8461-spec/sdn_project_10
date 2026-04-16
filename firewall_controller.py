from pox.core import core
import pox.openflow.libopenflow_01 as of

log = core.getLogger()

class Firewall(object):
    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)

    def _handle_PacketIn(self, event):
        packet = event.parsed

        # Example firewall rule:
        # Block traffic from host 10.0.0.1 to 10.0.0.2
        if packet.find('ipv4'):
            ip_packet = packet.find('ipv4')
            if ip_packet.srcip == "10.0.0.1" and ip_packet.dstip == "10.0.0.2":
                log.info("Blocked packet from %s to %s", ip_packet.srcip, ip_packet.dstip)
                return

        # Otherwise flood packet
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        self.connection.send(msg)

def launch():
    def start_switch(event):
        log.info("Controlling %s", event.connection)
        Firewall(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
