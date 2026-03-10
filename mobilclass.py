class Mobil:
    def __init__(self, merek, warna):
        self.merek = merek
        self.warna = warna

    def info(self):
        return f"Merek mobil: {self.merek}, Warna mobil: {self.warna}"

    def jalan(self):
        return f"{self.merek} sedang berjalan"

mobil1 = Mobil("Toyota", "Merah")

mobil1.info()
mobil1.jalan()