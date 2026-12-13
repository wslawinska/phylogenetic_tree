import pytest
from src.custom_parser import parse_newick


def test_parse_newick():
    """Sprawdza poprawne wczytanie drzewa i ponowny zapis do formatu Newick."""
    tree = parse_newick("((a,c),b);")

    assert tree.to_newick() == "((a,c),b);"


def test_relabel_leaf():
    """Sprawdza zmianę etykiety wskazanego liścia."""
    tree = parse_newick("((a,c),b);")
    tree.relabel_leaf("c", "X")

    assert tree.to_newick() == "((a,X),b);"


def test_get_leaves():
    """Sprawdza, czy drzewo poprawnie zwraca listę wszystkich liści."""
    tree = parse_newick("((a,c),(d,e));")
    leaves = tree.get_leaves()

    labels = [leaf.label for leaf in leaves]
    assert labels == ["a", "c", "d", "e"]


def test_invalid_newick_missing_semicolon():
    """Sprawdza reakcję na brak średnika na końcu."""
    with pytest.raises(ValueError):
        parse_newick("((a,c),b)")


def test_invalid_newick_unbalanced_parentheses():
    """Sprawdza reakcję na niedomknięty nawias."""
    with pytest.raises(ValueError):
        parse_newick("((a,c),b;")


def test_invalid_newick_too_many_closing_parentheses():
    """Sprawdza reakcję na za dużą liczbę nawiasów zamykających."""
    with pytest.raises(ValueError):
        parse_newick("((a,c)),b);")


def test_invalid_newick_empty_parentheses():
    """Sprawdza reakcję na puste nawiasy."""
    with pytest.raises(ValueError):
        parse_newick("((),b);")


def test_invalid_newick_empty_input():
    """Sprawdza reakcję na pusty napis lub sam średnik."""
    with pytest.raises(ValueError):
        parse_newick("")
    with pytest.raises(ValueError):
        parse_newick("   ;  ")


def test_single_leaf_tree():
    """Sprawdza drzewo składające się z pojedynczego liścia."""
    tree = parse_newick("a;")
    assert tree.is_leaf() is True
    assert tree.to_newick() == "a;"


def test_parse_newick_with_spaces():
    """Sprawdza, czy parser poprawnie ignoruje zbędne spacje."""
    tree = parse_newick("  (( a , c ) , b ) ; ")
    assert tree.to_newick() == "((a,c),b);"


def test_invalid_newick_missing_outer_parentheses():
    """Sprawdza reakcję na brak zewnętrznych nawiasów wokół całego drzewa."""
    with pytest.raises(ValueError):
        parse_newick("(a,b),c;")


def test_relabel_nonexistent_leaf():
    """Sprawdza, że zmiana nieistniejącego liścia nie psuje drzewa."""
    tree = parse_newick("((a,c),b);")
    tree.relabel_leaf("z", "X")
    assert tree.to_newick() == "((a,c),b);"