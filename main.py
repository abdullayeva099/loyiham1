class Mashina:
    def __init__(self, nomi, rangi , narxi):
        self.nomi = nomi
        self.rangi = rangi
        self.narxi = narxi

    def get_malumot(self):
        print(f"nomi {self.nomi}")
        print(f"rangi {self.rangi}")
        print(f"narxi {self.narxi}")

nexia = Mashina("Nexia", "rangi", "narxi")
cobalt = Mashina("Cobalt", "rangi", "cobalt")
nexia.get_malumot()





