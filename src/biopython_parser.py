from io import StringIO
from Bio import Phylo
from src.tree_model import Node


def load_tree_from_string(newick_str):
    """Wczytuje drzewo w formacie Newick z napisu za pomocą Bio.Phylo."""
    text = newick_str.strip()
    if not text or not text.endswith(";"):
        raise ValueError("Niepoprawny napis w formacie Newick.")

    handle = StringIO(text)
    tree = Phylo.read(handle, "newick")
    return tree


def load_tree_from_file(filepath):
    """Wczytuje drzewo w formacie Newick z pliku za pomocą Bio.Phylo."""
    return Phylo.read(filepath, "newick")


def save_tree_to_string(tree):
    """Zapisuje obiekt drzewa Bio.Phylo jako napis w formacie Newick."""
    handle = StringIO()
    Phylo.write(tree, handle, "newick")
    return handle.getvalue().strip()


def save_tree_to_file(tree, filepath):
    """Zapisuje obiekt drzewa Bio.Phylo w formacie Newick do pliku."""
    Phylo.write(tree, filepath, "newick")


def relabel_leaf_biopython(tree, old_label, new_label):
    """Zmienia etykietę wskazanego liścia w drzewie Bio.Phylo."""
    for clade in tree.get_terminals():
        if clade.name == old_label:
            clade.name = new_label


def _clade_to_node(clade):
    """Zamienia pojedynczy klad Bio.Phylo na obiekt klasy Node."""
    children = [_clade_to_node(child) for child in clade.clades]
    return Node(label=clade.name, children=children)


def parse_newick_biopython(newick_str):
    """Wczytuje napis w formacie Newick przez Bio.Phylo i zwraca drzewo Node."""
    bio_tree = load_tree_from_string(newick_str)
    return _clade_to_node(bio_tree.root)