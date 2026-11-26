# GDE 202-2027 Beadandó Python feladat ...
# Fejlesztő : Kovács Péter  -- Tanulókód: E2TETA

# autókölcsönző rendszer - console interfésszel

# szükséges library betöltések:
# abstract osztály és dátumkezelés
from abc import ABC, abstractmethod
from datetime import date, timedelta

class Auto(ABC):
    # Az autók absztrakt ősosztálya. nem példányosítható, de minden tulajdonsága öröklődik

    def __init__(self, rendszam: str, tipus: str, berleti_dij: int, uzemanyagtipus: str, hatotav: int):
        if not rendszam.strip() or not tipus.strip():
            raise ValueError("A rendszám és a típus nem lehet üres.")
        self.__rendszam = rendszam.strip().upper()
        self.__tipus = tipus.strip()
        self.berleti_dij = berleti_dij
        self.uzemanyagtipus = uzemanyagtipus.strip()
        self.hatotav = hatotav

    @property
    def rendszam(self):
        return self.__rendszam

    @property
    def tipus(self):
        return self.__tipus

    @property
    def berleti_dij(self):
        return self.__berleti_dij

    @property
    def uzemanyagtipus(self):
        return self.__uzemanyagtipus

    @property
    def hatotav(self):
        return self.__hatotav

    @berleti_dij.setter
    def berleti_dij(self, ertek):
        if not isinstance(ertek, int) or isinstance(ertek, bool) or ertek <= 0:
            raise ValueError("A bérleti díj pozitív egész szám legyen.")
        self.__berleti_dij = ertek

    @uzemanyagtipus.setter
    def uzemanyagtipus(self, ertek):
        if not isinstance(ertek, str):
            raise ValueError("Az üzemanyag tipus csak egy betű, (B)enzin vagy (D)izel vagy(E)lektromos lehet.")
        self.__uzemanyagtipus = ertek

    @hatotav.setter
    def hatotav(self, ertek):
        if not isinstance(ertek, int) or ertek <= 0 or ertek >= 5000:
            raise ValueError("A hatótáv 1 és 5000 közé eső pozitív egész szám legyen.")
        self.__hatotav = ertek

    @abstractmethod
    def adatok(self) -> str:
        # Az autó adatainak szöveges megjelenítése.
        return f"{self.rendszam} | {self.tipus} | {self.berleti_dij} | {self.uzemanyagtipus}) | {self.hatotav} "


class Szemelyauto(Auto):
    # Öröklődés AUTO osztályból
    def __init__(self, rendszam, tipus, berleti_dij, uzemanyagtipus,hatotav, ulesek_szama):
        super().__init__(rendszam, tipus, berleti_dij, uzemanyagtipus, hatotav)
        if not isinstance(ulesek_szama, int) or isinstance(ulesek_szama, bool) or ulesek_szama < 1:
            raise ValueError("Az ülések száma pozitív egész szám legyen.")
        self.__ulesek_szama = ulesek_szama

    @property
    def ulesek_szama(self):
        return self.__ulesek_szama

    def adatok(self):
        return f"Személyautó: {self.tipus} | rendszám: {self.rendszam} | ülések: {self.ulesek_szama} | üzemanyag {self.uzemanyagtipus} | hatótáv: {self.hatotav} km | napidij {self.berleti_dij} Forint/nap"


class Teherauto(Auto):
    # Öröklődés AUTO osztályból, új saját tulajdonság: teherbírás, felülírt adatok metódus
    def __init__(self, rendszam, tipus, berleti_dij, teherbiras_kg, hatotav, uzemanyagtipus):
        super().__init__(rendszam, tipus, berleti_dij, uzemanyagtipus, hatotav)
        if not isinstance(teherbiras_kg, int) or teherbiras_kg <= 0:
            raise ValueError("A teherbírás pozitív egész szám legyen.")
        self.__teherbiras_kg = teherbiras_kg

    @property
    def teherbiras_kg(self):
        return self.__teherbiras_kg

    def adatok(self):
        return f"Teherautó: {self.tipus} | rendszám: {self.rendszam} | teherbírás: {self.teherbiras_kg} kg | napidij: {self.berleti_dij} Forint/nap"

class Berles:
    # Egy autó egyetlen naptári napra szóló bérlése.

    def __init__(self, azonosito: int, auto: Auto, datum: date):
        if not isinstance(auto, Auto):
            raise TypeError("Csak Auto típusú jármű bérelhető.")
        if not isinstance(datum, date) or isinstance(datum, __import__('datetime').datetime):
            raise TypeError("A dátumnak date típusúnak kell lennie.")
        if datum < date.today():
            raise ValueError("Múltbeli napra nem lehet új bérlést rögzíteni.")
        self.__azonosito = azonosito
        self.__auto = auto
        self.__datum = datum

    @property
    def azonosito(self):
        return self.__azonosito

    @property
    def auto(self):
        return self.__auto

    @property
    def datum(self):
        return self.__datum

    @property
    def ar(self):
        return self.__auto.berleti_dij

    def __str__(self):
        return f"#{self.azonosito} | {self.datum} | {self.auto.rendszam} ({self.auto.tipus}) | {self.ar} Ft"


class Autokolcsonzo:
    def __init__(self, nev: str):
        if not nev.strip():
            raise ValueError("A kölcsönző neve nem lehet üres.")
        self.__nev = nev
        self.__autok = {}
        self.__berlesek = {}
        self.__kovetkezo_azonosito = 1

    @property
    def nev(self):
        return self.__nev

    @property
    def autok(self):
        return tuple(self.__autok.values())

    @property
    def berlesek(self):
        return tuple(self.__berlesek.values())

    def auto_hozzaadas(self, auto: Auto):
        # az autok listát bővítjük a kapott auto objektummal
        if not isinstance(auto, Auto):
            raise TypeError("Csak Auto típusú objektum adható hozzá.")
        if auto.rendszam in self.__autok:
            raise ValueError("Ez a rendszám már szerepel a rendszerben.")
        self.__autok[auto.rendszam] = auto

    def auto_elerheto(self, rendszam: str, datum: date) -> bool:
        if rendszam.upper() not in self.__autok:
            raise ValueError("Nincs ilyen rendszámú autó.")
        return not any(
            b.auto.rendszam == rendszam.upper() and b.datum == datum
            for b in self.__berlesek.values()
        )

    def auto_berles(self, rendszam: str, datum: date) -> int:
        # Bérlés rögzítése; visszatér a napi bérleti díjjal.
        if not isinstance(datum, date) or isinstance(datum, __import__('datetime').datetime):
            raise TypeError("Érvénytelen dátumtípus.")
        if datum < date.today():
            raise ValueError("Múltbeli dátumra nem lehet bérelni.")
        rendszam = rendszam.strip().upper()
        if not self.auto_elerheto(rendszam, datum):
            raise ValueError("Az autó ezen a napon már foglalt.")
        berles = Berles(self.__kovetkezo_azonosito, self.__autok[rendszam], datum)
        self.__berlesek[berles.azonosito] = berles
        self.__kovetkezo_azonosito += 1
        return berles.ar

    def berles_lemondasa(self, azonosito: int):
        if azonosito not in self.__berlesek:
            raise ValueError("Nincs ilyen azonosítójú bérlés.")
        del self.__berlesek[azonosito]

    def berlesek_listazasa(self):
        if not self.__berlesek:
            print("Nincsenek bérlések.")
        else:
            # for ciklussal simán kiiratom a berles lista elemeit
            for berles in self.__berlesek.values():
                print(berles)


def kezdo_adatok() -> Autokolcsonzo:
    kolcsonzo = Autokolcsonzo("E2TETA Python Autókölcsönző KFT")
    kolcsonzo.auto_hozzaadas(Szemelyauto("GKI-777", "Ford Fiesta", 15000, "B",150,4))
    kolcsonzo.auto_hozzaadas(Szemelyauto("GUT-742", "BYD Senzen", 20000, "E", 200,5))
    kolcsonzo.auto_hozzaadas(Szemelyauto("FDD-333", "Suzuki Swift", 9000, "B",1650,4))
    kolcsonzo.auto_hozzaadas(Teherauto("AAG-789", "Ford Transit", 22000,23000,500,"D"))
    #kolcsonzo.auto_hozzaadas(Teherauto("AGI-529", "WW road", 22000,23000,500,"D"))
    #kolcsonzo.auto_hozzaadas(Teherauto("AOZ-925", "VOLVO Transit", 22000,23000,500,"D"))

    # Négy bérlés három autóval: egy autó különböző napokon többször bérelhető.
    ma = date.today()
    for rendszam, napok in [("GKI-777", 0), ("GUT-742", 0), ("FDD-333", 1), ("AAG-789", 2)]:
        kolcsonzo.auto_berles(rendszam, ma + timedelta(days=napok*2))
    return kolcsonzo

def menu():
    # a feladatban leírtak szerint az autók és a bérlések adattároló listáit kezdő adatokkal feltöltöm
    kolcsonzo = kezdo_adatok()

    # menürendszer kirakása végtelen ciklusban, amint egy menüpont lefutott újra visszakerül ide a vezérlés
    while True:
        print(f"\n=== {kolcsonzo.nev} ===")
        print("1. Autók listázása")
        print("2. Autó bérlése")
        print("3. Bérlés lemondása")
        print("4. Aktuális bérlések listázása")
        print("0. Kilépés")
        valasztas = input("Választás: ").strip()
        # ha egyszerü hibát okoz a felhasználó, akkor azt hibakezeléssel elkapom
        # csak a felsorolt menüpontok értelmezettek, más input-ra hibaüzenetet adok
        try:
            if valasztas == "1":
                for auto in kolcsonzo.autok:
                    print(auto.adatok())
            elif valasztas == "2":
                rendszam = input("Rendszám: ")
                datum = date.fromisoformat(input("Bérlés napja (ÉÉÉÉ-HH-NN): ").strip())
                ar = kolcsonzo.auto_berles(rendszam, datum)
                print(f"Sikeres bérlés! Fizetendő: {ar} Ft")
            elif valasztas == "3":
                azonosito = int(input("Lemondandó bérlés azonosítója: "))
                kolcsonzo.berles_lemondasa(azonosito)
                print("A bérlést lemondtuk.")
            elif valasztas == "4":
                kolcsonzo.berlesek_listazasa()
            elif valasztas == "0":
                print("Progam vége!")
                break
            else:
                print("Ismeretlen menüpont.")
        except (ValueError, TypeError) as hiba:
            print(f"Hiba: {hiba}")
        except (EOFError, KeyboardInterrupt):
            print("\nKilépés.")
            break

# fő program indítása
menu()
