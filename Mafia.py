class Pracownik:
    def __init__(self,imie,nazwisko,wiek,rola,wyplata,lojalnosc,doswiadczenie,status_pracownika):
        self.imie = imie
        self.nazwisko = nazwisko
        self.wiek = wiek
        self.rola = rola
        self.wyplata = wyplata
        self.lojalnosc = lojalnosc
        self.doswiadczenie = doswiadczenie
        self.status_pracownika = True

    def pokaz_informacje(self):
        print(f"Imie - {self.imie}, Nazwisko - {self.nazwisko}, Wiek - {self.wiek}, Rola - {self.rola}, Wypłata - {self.wyplata}, Lojalność - {self.lojalnosc}, Status pracownika - {self.status_pracownika}")

    def zmien_wartosc(self):
        self.lojalnosc = int(input("Na jaką lojalność chcesz się zmienić (1-100)?"))
    def zwolnij(self):
        self.status_pracownika = False

class Gang:
    def __init__(self,nazwa,liczba_czlonkow,sila,pieniadze_gangu,terytoria):
        self.nazwa = nazwa
        self.sila = sila
        self.liczba_czlonkow = liczba_czlonkow
        self.pieniadze_gangu = pieniadze_gangu
        self.terytoria = terytoria

    def pokaz_informacje(self):
        print(f"Nazwa gangu - {self.nazwa}, Siła gangu - {self.sila}, Liczba członków gangu - {self.liczba_czlonkow}, Pieniądze gangu - {self.pieniadze_gangu}, Terytoria gangu - {self.terytoria}")

    def atakuj(self):

    def zmien_sile(self):
        self.sila = int(input("Jaką siłe chcesz zeby posiadał ten gang (1-100)?"))
class Gracz:
    def __init__(self,pseudonim,pieniadze,reputacja,poziom,doswiadczenie,pracownicy,terytoria):
        self.pseudonim = pseudonim
        self.pieniadze = pieniadze

