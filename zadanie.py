import random
import time

class Auto:
    def __init__(self, marka, paliwo=100):
        self.marka = marka
        self.paliwo = paliwo  # 100 - pełny bak, 0 - brak paliwa

    def jedz(self, dystans, czlowiek):
        """Człowiek mówi samochodowi, żeby jechał. Samochód sprawdza, czy ma wystarczająco paliwa."""
        if self.paliwo >= dystans * 0.1:  # Auto zużywa 0.1 jednostki paliwa na każdy kilometr
            self.paliwo -= dystans * 0.1
            print(f"{czlowiek.imie} mówi: 'Jedźmy na {dystans} km!'")
            print(f"Auto {self.marka} przejechało {dystans} km. Pozostało paliwa: {self.paliwo:.1f} jednostki.")
        else:
            print(f"{czlowiek.imie} mówi: 'Niestety, nie mamy wystarczająco paliwa, musimy zatankować!'")
            czlowiek.zatankuj(self)  # Człowiek może zatankować auto

    def zatankuj(self, ilosc, czlowiek):
        """Człowiek mówi samochodowi, żeby zatankował paliwo."""
        if self.paliwo + ilosc > 100:
            self.paliwo = 100
            print(f"{czlowiek.imie} zatankował auto {self.marka} do pełna!")
        else:
            self.paliwo += ilosc
            print(f"{czlowiek.imie} zatankował auto {self.marka} o {ilosc} jednostek paliwa.")

    def pokaz_paliwo(self):
        print(f"Pozostało paliwa w samochodzie {self.marka}: {self.paliwo:.1f} jednostki.")

class Human:
    def __init__(self, imie, energia=100, nastroj=100):
        self.imie = imie
        self.energia = energia  # 100 - pełna energia, 0 - wyczerpany
        self.nastroj = nastroj  # 100 - świetny nastrój, 0 - bardzo zły nastrój

    def pracuj(self):
        if self.energia > 20:
            self.energia -= 20
            self.nastroj -= 10
            print(f"{self.imie} pracuje ciężko. Energia: {self.energia}, Nastrój: {self.nastroj}")
        else:
            print(f"{self.imie} jest zbyt zmęczony, by pracować.")

    def odpocznij(self):
        self.energia = 100
        self.nastroj = 100
        print(f"{self.imie} odpoczął i odzyskał pełną energię oraz świetny nastrój.")

    def jedz(self):
        if self.nastroj < 100:
            self.nastroj += 10
            print(f"{self.imie} zjadł posiłek i poczuł się lepiej! Nastrój: {self.nastroj}")
        else:
            print(f"{self.imie} nie jest głodny.")

    def sprawdz_potrzeby(self):
        print(f"\nPotrzeby {self.imie}:")
        print(f"Energia: {self.energia}/100")
        print(f"Nastrój: {self.nastroj}/100")

    def zatankuj(self, auto):
        """Człowiek mówi samochodowi, żeby zatankował paliwo."""
        auto.zatankuj(50, self)  # Człowiek może zatankować auto

    def czy_zyje(self):
        if self.energia <= 0 or self.nastroj <= 0:
            print(f"{self.imie} jest zbyt zmęczony i ma zły nastrój! Musi odpocząć.")
            return False
        return True

# Tworzenie obiektów Human i Auto
czlowiek = Human("Janek")
auto = Auto("Toyota")

# Symulacja dnia
while czlowiek.czy_zyje():
    czlowiek.sprawdz_potrzeby()
    auto.pokaz_paliwo()

    # Losowo wybieramy czynność dla człowieka
    czynnosci = [czlowiek.pracuj, czlowiek.odpocznij, czlowiek.jedz]
    random.choice(czynnosci)()

    # Losowo wybieramy podróż samochodową, człowiek może kazać samochodowi jechać
    if auto.paliwo > 10:  # Tylko jeśli paliwa jest wystarczająco dużo
        dystans = random.randint(5, 50)
        auto.jedz(dystans, czlowiek)

    # Symulacja upływającego czasu - zmniejszamy potrzeby
    czlowiek.energia -= random.randint(5, 10)
    czlowiek.nastroj -= random.randint(5, 10)
    time.sleep(2)

    # Sprawdzamy, czy czlowiek musi zatankować
    if auto.paliwo < 20: dystans = random.randint(5, 50)

print("Symulacja zakończona.")