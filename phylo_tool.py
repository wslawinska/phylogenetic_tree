import argparse
from pathlib import Path

from src.biopython_parser import parse_newick_biopython
from src.custom_parser import parse_newick
from src.tree_plot import show_tree


def _load_newick_text(source):
    """Wczytuje zapis Newick z pliku lub zwraca przekazany napis bezpośrednio."""
    path = Path(source)
    if path.is_file():
        return path.read_text(encoding="utf-8").strip()
    return source.strip()


def _count_nodes_and_leaves(node):
    """Zlicza łączną liczbę węzłów i liści w drzewie."""
    if node.is_leaf():
        return 1, 1

    total_nodes = 1
    total_leaves = 0
    for child in node.children:
        nodes, leaves = _count_nodes_and_leaves(child)
        total_nodes += nodes
        total_leaves += leaves
    return total_nodes, total_leaves


def main():
    """Uruchamia narzędzie wiersza poleceń do analizy i wizualizacji drzew."""
    parser = argparse.ArgumentParser(
        description="Przetwarzanie i wizualizacja drzew filogenetycznych w formacie Newick."
    )
    parser.add_argument(
        "source",
        help="Ścieżka do pliku Newick lub bezpośredni zapis drzewa w formacie Newick",
    )
    parser.add_argument(
        "--parser",
        choices=["custom", "biopython"],
        default="custom",
        help="Wybór parsera: własny (custom) lub Biopython (biopython)",
    )
    parser.add_argument(
        "--relabel",
        nargs=2,
        metavar=("STARA_NAZWA", "NOWA_NAZWA"),
        help="Zmiana etykiety wskazanego liścia przed wyświetleniem drzewa",
    )
    parser.add_argument(
        "--output",
        help="Ścieżka zapisu zmodyfikowanego drzewa do pliku w formacie Newick",
    )
    parser.add_argument(
        "--title",
        default="Drzewo filogenetyczne",
        help="Tytuł wykresu wyświetlanego w przeglądarce",
    )
    parser.add_argument(
        "--no-plot",
        action="store_true",
        help="Wyłączenie otwierania wykresu w przeglądarce",
    )

    args = parser.parse_args()
    newick_text = _load_newick_text(args.source)

    # parsowanie napisu w formacie Newick wybranym parserem do struktury Node
    if args.parser == "biopython":
        root = parse_newick_biopython(newick_text)
    else:
        root = parse_newick(newick_text)

    # opcjonalna zmiana etykiety wskazanego liścia
    if args.relabel:
        old_label, new_label = args.relabel
        root.relabel_leaf(old_label, new_label)

    # opcjonalny zapis zmodyfikowanego drzewa do pliku Newick
    if args.output:
        Path(args.output).write_text(root.to_newick() + "\n", encoding="utf-8")

    # wyświetlenie podstawowych statystyk drzewa w terminalu
    total_nodes, total_leaves = _count_nodes_and_leaves(root)
    leaves_names = [leaf.label for leaf in root.get_leaves() if leaf.label]

    print(f"Parser: {args.parser}")
    print(f"Liczba wszystkich węzłów: {total_nodes}")
    print(f"Liczba liści: {total_leaves}")
    print(f"Liście: {', '.join(leaves_names)}")
    print(f"Zapis Newick: {root.to_newick()}")

    # wyświetlenie drzewa w przeglądarce
    if not args.no_plot:
        show_tree(root, title=args.title)


if __name__ == "__main__":
    main()