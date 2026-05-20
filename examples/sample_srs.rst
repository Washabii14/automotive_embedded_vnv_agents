Gateway routing — software requirements (example)
==================================================

.. req:: SRS-GW-0100
   :status: draft
   :tracesto: SYS-GW-0100
   :feature: EthRouting

   When an Ethernet frame with destination MAC ``AA:BB:CC:DD:EE:FF`` is received on
   VLAN 10, the gateway shall forward it to VLAN 20 if firewall rule ``FW-12`` allows.

.. req:: SRS-GW-0101
   :status: draft
   :tracesto: SYS-GW-0101
   :feature: EthRouting

   If firewall rule ``FW-12`` denies the frame, the gateway shall drop the frame and
   increment counter ``DropFw12`` within 5 ms.

.. req:: SRS-GW-0200
   :status: draft
   :tracesto: SYS-GW-0200
   :feature: DiagGateway

   The gateway shall route UDS request ``0x22 ReadDataByIdentifier`` to the target
   logical address configured in ``RoutingTable_Diag`` when DoIP is active.
