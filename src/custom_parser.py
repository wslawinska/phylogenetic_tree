from src.tree_model import Node


def parse_newick(newick_str):
    """Zamienia napis w formacie Newick na strukturę drzewa złożoną z obiektów Node."""
    text = newick_str.strip()
    if not text:
        raise ValueError("Podany napis Newick jest pusty.")

    if not text.endswith(";"):
        raise ValueError("Napis w formacie Newick musi kończyć się średnikiem.")

    text = text[:-1].strip()
    if not text:
        raise ValueError("Drzewo nie zawiera żadnych danych.")

    # uwzględnienie przypadku, gdy drzewo ma tylko jeden liść
    if "(" not in text and ")" not in text and "," not in text:
        return Node(label=text)

    stack = []
    root = None
    current_label = ""

    for char in text:
        if char == "(":
            # nawias otwierający = nowy węzeł wewnętrzny
            new_node = Node()
            if stack:
                stack[-1].children.append(new_node)
            else:
                root = new_node
            stack.append(new_node)

        elif char == ",":
            # przecinek = koniec nazwy poprzedniego liścia
            if not stack:
                raise ValueError("Struktura drzewa jest błędna, przecinek znajduje się poza nawiasami.")
            if current_label.strip():
                stack[-1].children.append(Node(label=current_label.strip()))
                current_label = ""

        elif char == ")":
            # nawias zamykający = zamknięcie bieżącego poddrzewa
            if not stack:
                raise ValueError("Napis zawiera za dużo nawiasów zamykających.")
            if current_label.strip():
                stack[-1].children.append(Node(label=current_label.strip()))
                current_label = ""

            finished_node = stack.pop()

            if len(finished_node.children) == 0:
                raise ValueError("Struktura drzewa jest błędna, zawiera puste nawiasy.")

        else:
            # zbieramy kolejne litery nazwy liścia
            current_label += char

    if stack:
        raise ValueError("W napisie brakuje nawiasu zamykającego.")

    if root is None:
        raise ValueError("Nie udało się odczytać drzewa.")

    return root