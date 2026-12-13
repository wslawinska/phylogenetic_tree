import pytest
from src.biopython_parser import (
    load_tree_from_string,
    load_tree_from_file,
    save_tree_to_string,
    save_tree_to_file,
    relabel_leaf_biopython,
    parse_newick_biopython
)
from src.tree_model import Node


def test_load_and_save_newick_string():
    """Sprawdza poprawne wczytanie drzewa i ponowny zapis do formatu Newick przez Bio.Phylo."""
    tree = load_tree_from_string("((a,c),b);")
    result = save_tree_to_string(tree)
    assert "a" in result
    assert "b" in result
    assert "c" in result
    assert result.endswith(";")


def test_relabel_leaf_biopython():
    """Sprawdza zmianę etykiety liścia w obiekcie drzewa Bio.Phylo."""
    tree = load_tree_from_string("((a,c),b);")
    relabel_leaf_biopython(tree, "b", "Z")
    terminals = [clade.name for clade in tree.get_terminals()]
    assert terminals == ["a", "c", "Z"]


def test_save_and_load_file(tmp_path):
    """Sprawdza zapis drzewa do pliku i jego ponowne odczytanie."""
    tree = load_tree_from_string("((a,c),b);")
    file_path = tmp_path / "test_tree.nwk"

    save_tree_to_file(tree, str(file_path))
    loaded_tree = load_tree_from_file(str(file_path))

    terminals = [clade.name for clade in loaded_tree.get_terminals()]
    assert terminals == ["a", "c", "b"]


def test_invalid_newick_biopython():
    """Sprawdza reakcję na niepoprawny napis w formacie Newick."""
    with pytest.raises(ValueError):
        load_tree_from_string("((a,c),b)")
    with pytest.raises(ValueError):
        load_tree_from_string("")


def test_parse_newick_biopython():
    """Sprawdza, czy parser Biopythona poprawnie zwraca drzewo Node."""
    root = parse_newick_biopython("((A,B),C);")

    assert isinstance(root, Node)
    assert root.is_leaf() is False
    assert [leaf.label for leaf in root.get_leaves()] == ["A", "B", "C"]