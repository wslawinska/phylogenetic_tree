from io import StringIO
from Bio import Phylo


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