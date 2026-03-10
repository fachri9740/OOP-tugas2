import unittest
from mobilclass import Mobil

class TestMobil(unittest.TestCase):

    def setUp(self):
        self.mobil = Mobil("Toyota", "Merah")

    def test_info(self):
        hasil = self.mobil.info()
        self.assertEqual(hasil, "Merek mobil: Toyota, Warna mobil: Merah")

    def test_jalan(self):
        hasil = self.mobil.jalan()
        self.assertEqual(hasil, "Toyota sedang berjalan")


if __name__ == "__main__":
    unittest.main()
    