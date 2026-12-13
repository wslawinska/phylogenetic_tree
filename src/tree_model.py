from __future__ import annotations
from typing import List, Optional


class Node:
    """Klasa reprezentująca pojedynczy węzeł lub liść drzewa."""

    def __init__(self, label=None, children=None):
        self.label = label
        if children is None:
            self.children = []
        else:
            self.children = children

    def is_leaf(self):
        """Zwraca True, jeśli węzeł jest liściem."""
        return len(self.children) == 0

    def get_leaves(self):
        """Zwraca listę wszystkich liści w tym drzewie."""
        if self.is_leaf():
            return [self]

        leaves = []
        for child in self.children:
            leaves.extend(child.get_leaves())
        return leaves

    def relabel_leaf(self, old_label, new_label):
        """Zmienia etykietę wskazanego liścia na nową."""
        for leaf in self.get_leaves():
            if leaf.label == old_label:
                leaf.label = new_label

    def to_newick(self, is_root=True):
        """Zamienia strukturę drzewa z powrotem na napis w formacie Newick."""
        if self.is_leaf():
            result = self.label
        else:
            parts = []
            for child in self.children:
                parts.append(child.to_newick(is_root=False))
            result = "(" + ",".join(parts) + ")"

        if is_root:
            return result + ";"
        return result