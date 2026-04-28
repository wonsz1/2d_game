# Dokument Wymagań Produktowych (PRD)
## Retro Platformer Adventure

### 1. Wizja Produktu

**Nazwa Projektu:** Retro Platformer Adventure  
**Gatunek:** 2D Platformer z elementami RPG i przygody  
**Styl:** Retro-stylowa gra z eksploracją różnych biomów  
**Platforma:** PC (Windows, macOS, Linux)  
**Technologia:** Python + Pygame  

### 2. Cele Projektu

Stworzenie wciągającej gry platformerowej łączącej:
- Eksplorację zróżnicowanych środowisk
- System rozwoju postaci i ekwipunku
- Balans między akcją a odkrywaniem
- Prostą fabułę z możliwością rozbudowy

### 3. Grupa Docelowa

- Gracze lubiący klasyczne platformerki
- Fani gier retro z nowoczesnymi mechanikami
- Gracze preferujący eksplorację nad czystą akcją
- Osoby szukające relaksującej ale angażującej rozgrywki

### 4. Kluczowe Funkcje

#### 4.1 System Ruchu Postaci
- **Chodzenie:** podstawowy ruch w lewo/prawo
- **Skok:** standardowy skok z grawitacją
- **Wspinaczka:** możliwość wspinania się po某些 ścianach
- **Ślizg/Unik:** szybki ruch unikający ataków

#### 4.2 System Środowisk (Biomów)
1. **Biom Leśny:** las z platformami drzew, zbieractwo
2. **Biom Górzysty/Zimowy:** góry, śnieg, lodowe platformy
3. **Biom Pustynny:** piasek, oazy, ukryte skarby
4. **Biom Ruin:** starożytne budowle, pułapki
5. **Biom Jaskiń:** podziemia, minerały, mroczne stworzenia

#### 4.3 System Przedmiotów
- **Skrzynie:** ukryte skarby i przedmioty
- **Drop z wrogów:** materiały do craftingu
- **Kategorie przedmiotów:**
  - Ulepszenia ekwipunku
  - Bronie (melee, dystansowe)
  - Składniki do wywarów leczniczych
  - Artefakty specjalne

#### 4.4 System Walczący
- **Wrogowie:** prosta AI z różnymi wzorcami ruchu
- **Typy ataków:**
  - Ataki wręcz
  - Ataki żywiołowe (ogień, woda, ziemia, powietrze)
- **System obrony:** punkty życia + punkty obrony żywiołowej

#### 4.5 System Rozwoju
- **Punkty życia i obrony**
- **Ulepszanie ekwipunku**
- **Umiejętności specjalne**
- **System poziomów doświadczenia**

#### 4.6 System Zapisu i Postępu
- **Ogniska:** punkty zapisu (kilka na poziom)
- **Osady:** bezpieczne strefy z ogniskami i skrytkami
- **Ekwipunek:** zarządzanie przedmiotami
- **Postęp:** odblokowywanie nowych obszarów

### 5. Struktura Poziomów

#### 5.1 Boss Fights
- Każdy biom kończy się bossem
- Bossowie mają unikalne mechaniki
- Wymagają strategii i przygotowania

#### 5.2 Easter Eggs i Sekrety
- Ukryte obszary
- Secret skarby
- Referencje do klasycznych gier
- Ukryte questy

### 6. MVP (Minimum Viable Product)

#### 6.1 Podstawowe Funkcje
- **1 postać** z podstawowym ruchem (chodzenie, skok)
- **3 poziomy** (jeden biom)
- **Zbieranie przedmiotów** z skrzyń
- **Prości wrogowie** z podstawowym AI
- **Podstawowy UI** (punkty życia, ekwipunek)
- **System zapisu** przy ogniskach

#### 6.2 Minimalny Content
- **Biom Leśny** jako pierwszy biom
- **Podstawowe przedmioty** (lecznicze, ulepszenia)
- **2-3 typy wrogów**
- **1 boss** na końcu biomu
- **Osada** z podstawowymi NPC

### 7. Rozszerzenia (Post-MVP)

#### 7.1 Dodatkowe Biom
- Górzysty/Zimowy
- Pustynny
- Ruin
- Jaskiń

#### 7.2 Zaawansowane Mechaniki
- Ruchome platformy
- Zaawansowane umiejętności specjalne
- System craftingu
- Więcej typów broni

#### 7.3 Rozbudowana Fabuła
- Główny wątek fabularny
- Postacie NPC z questami
- Historia świata i biomów

### 8. Wymagania Techniczne

#### 8.1 Podstawowe
- **Python 3.8+**
- **Pygame 2.5+**
- **Rozdzielczość:** 800x600 (skalowalna)
- **FPS:** 60

#### 8.2 Zasoby
- **Grafika:** pixel art, retro styl
- **Dźwięk:** chiptune-style muzyka i efekty
- **Zapis:** pliki JSON/XML

#### 8.3 Architektura
- **Modułowa struktura:** oddzielne klasy dla gracza, wrogów, poziomów
- **System zdarzeń:** obsługa inputu i kolizji
- **Menadżer stanów:** menu, gameplay, pauza

### 9. Harmonogram Rozwoju

#### Faza 1: MVP (2-3 tygodnie)
- Podstawowy ruch i fizyka
- Jeden biom (leśny)
- Prości wrogowie
- Podstawowy UI
- System zapisu

#### Faza 2: Rozszerzenie (4-6 tygodni)
- Dodatkowe biom
- Boss fights
- Umiejętności specjalne
- Rozbudowany ekwipunek

#### Faza 3: Polerowanie (2-3 tygodnie)
- Dźwięk i muzyka
- Easter eggs
- Balansowanie gry
- Optymalizacja

### 10. Sukces Produktu

#### 10.1 Mierniki
- **Czas gry:** minimum 2-3 godziny dla MVP
- **Retencja:** ukończenie pierwszego biomu przez 70% graczy
- **Engagement:** odkrycie wszystkich sekretów przez 30% graczy

#### 10.2 Cele Jakościowe
- **Stabilność:** brak crashów
- **Wydajność:** stałe 60 FPS
- **UX:** intuicyjne sterowanie
- **Balans:** progresja trudności

---

**Wersja Dokumentu:** 1.0  
**Data:** 27 kwietnia 2026  
**Autor:** AI Assistant + User
