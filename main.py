class Hayvon:
    def __init__(self, nomi, yoshi):
        self.nomi = nomi
        self.yoshi = yoshi

    def hayvon_haqqida(self):
        print(f"Hayvon nomi: {self.nomi}, yoshi: {self.yoshi}")

class It(Hayvon):
    def __init__(self, nomi, yoshi, tur):
        super().__init__(nomi, yoshi)
        self.turi = tur

    def hayvon_haqqida(self):
        super().hayvon_haqqida()
        print(f"It turi: {self.turi}")

class Mushuk(Hayvon):
    def __init__(self, nomi, yoshi, rang):
        super().__init__(nomi, yoshi)
        self.rangi = rang

    def hayvon_haqqida(self):
        super().hayvon_haqqida()
        print(f"Mushuk rangi: {self.rangi}")

class Ot(Hayvon):
    def __init__(self, nomi, yoshi, boyi):
        super().__init__(nomi, yoshi)
        self.boyi = boyi

    def hayvon_haqqida(self):
        super().hayvon_haqqida()
        print(f"Ot boyi: {self.boyi}")

hayvon1 = It("Max", 5, "Taxta it")
hayvon2 = Mushuk("Whiskas", 3, "qora")
hayvon3 = Ot("Korol", 10, "1.80m")

hayvon1.hayvon_haqqida()
print()
hayvon2.hayvon_haqqida()
print()
hayvon3.hayvon_haqqida()

class Hayvonlar:
    def __init__(self):
        self.hayvonlar = []

    def hayvon_qoshish(self, hayvon):
        self.hayvonlar.append(hayvon)

    def hayvonlar_haqqida(self):
        for hayvon in self.hayvonlar:
            hayvon.hayvon_haqqida()
            print()

hayvonlar = Hayvonlar()
hayvonlar.hayvon_qoshish(hayvon1)
hayvonlar.hayvon_qoshish(hayvon2)
hayvonlar.hayvon_qoshish(hayvon3)

hayvonlar.hayvonlar_haqqida()