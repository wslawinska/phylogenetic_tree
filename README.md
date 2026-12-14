# Phylogenetic Tree Tool (`phylo_tool.py`)

## Narzędzie do analizy i wizualizacji drzew filogenetycznych (Newick)
Aplikacja w języku Python służąca do wczytywania, modyfikacji, eksportu i wizualizacji drzew filogenetycznych zapisanych w formacie Newick.

## Struktura projektu
```text
phylogenetic_tree/
├── phylo_tool.py                   # Główny skrypt uruchomieniowy (interfejs)
├── requirements.txt                # Lista wymaganych bibliotek
├── README.md                       # Dokumentacja projektu
├── src/
│   ├── __init__.py
│   ├── tree_model.py               # Reprezentacja węzłów, statystyki drzewa, zmiana etykiet i eksport Newick
│   ├── custom_parser.py            # Własny parser formatu Newick
│   ├── biopython_parser.py         # Adapter parsera oparty o bibliotekę Biopython (Bio.Phylo)
│   └── tree_plot.py                # Budowa grafu (NetworkX) i wykres (Plotly)
└── tests/
    ├── __init__.py
    ├── test_custom_parser.py       # Testy jednostkowe modelu drzewa i własnego parsera
    ├── test_biopython_parser.py    # Testy jednostkowe parsera Biopython
    ├── test_tree_plot.py           # Testy jednostkowe modułu wizualizacji
    └── test_phylo_tool.py          # Testy integracyjne interfejsu
```

## Instalacja
Utwórz i aktywuj środowisko wirtualne
```bash
python3 -m venv .venv
source .venv/bin/activate
```
Zainstaluj wymagane biblioteki
```bash
pip install -r requirements.txt
```

## Uruchomienie i przykłady użycia
Podstawowa analiza i wizualizacja w przeglądarce
```bash
python phylo_tool.py "((A,B),(C,D));"
```
Wczytanie drzewa z pliku z użyciem parsera Biopython
```bash
python phylo_tool.py data/tree.nwk --parser biopython
```
Zmiana etykiety liścia i zapis zmodyfikowanego drzewa do pliku (bez otwierania wykresu)
```bash
python phylo_tool.py "((A,B),C);" --relabel B Nowy_B --output wynik.nwk --no-plot
```
Własny tytuł wykresu
```bash
python phylo_tool.py "(((Felis_catus,Felis_silvestris),Lynx_lynx),(Panthera_leo,Panthera_tigris));" --title "Filogeneza kotowatych"
```

## Dostępne opcje wiersza poleceń (`--help`)
`source` - napis Newick lub ścieżka do pliku z drzewem

`--parser {custom,biopython}` - wybór parsera (domyślnie custom)

`--relabel STARA NOWA` - zmiana nazwy wskazanego liścia

`--output PLIK` - zapis wynikowego drzewa w formacie Newick do pliku

`--title TYTUL` - własny tytuł wykresu

`--no-plot` - pominięcie generowania wykresu (wyświetlenie wyłącznie statystyk w terminalu)

## Testy
Wszystkie testy jednostkowe i integracyjne można uruchomić poleceniem:
```bash
pytest
```