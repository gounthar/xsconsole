"""Test case for Data.ScanLspci(): which PCI devices are listed as storage controllers"""
import os
import sys
import unittest

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from XSConsoleData import Data

LSPCI_MM = [
    '00:17.0 "SATA controller" "Intel Corporation" "SATA AHCI Controller" -r10 -p01 "Dell" "Device 085a"',
    '01:00.0 "Non-Volatile memory controller" "Toshiba Corporation" "XG5 NVMe SSD Controller" -p02 '
    '"Toshiba Corporation" "XG5 NVMe SSD Controller"',
    '02:00.0 "Ethernet controller" "Intel Corporation" "I210 Gigabit Network Connection" -r03 "Dell" "Device 085a"',
]


class TestScanLspci(unittest.TestCase):

    def test_nvme_is_a_storage_controller(self):
        data = Data()
        data.data = {}
        data.ScanLspci(LSPCI_MM)
        classes = [devClass for devClass, _ in data.data['lspci']['storage_controllers']]
        self.assertEqual(classes, ['SATA controller', 'Non-Volatile memory controller'])


if __name__ == "__main__":
    unittest.main()
