import sys
import pytest
from phylo_tool import main


def test_phylo_tool_custom_parser_and_relabel(monkeypatch, capsys, tmp_path):
    """Sprawdza działanie skryptu z własnym parserem, zmianą etykiety i zapisem do pliku."""
    input_file = tmp_path / "input.nwk"
    output_file = tmp_path / "output.nwk"
    input_file.write_text("((A,B),C);\n", encoding="utf-8")

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "phylo_tool.py",
            str(input_file),
            "--parser",
            "custom",
            "--relabel",
            "B",
            "B_new",
            "--output",
            str(output_file),
            "--no-plot",
        ],
    )

    main()
    captured = capsys.readouterr()

    assert "Parser: custom" in captured.out
    assert "Liczba wszystkich węzłów: 5" in captured.out
    assert "Liczba liści: 3" in captured.out
    assert "Liście: A, B_new, C" in captured.out
    assert output_file.read_text(encoding="utf-8").strip() == "((A,B_new),C);"


def test_phylo_tool_biopython_parser(monkeypatch, capsys):
    """Sprawdza uruchomienie skryptu z parserem Biopythona."""
    monkeypatch.setattr(
        sys,
        "argv",
        ["phylo_tool.py", "((X,Y),Z);", "--parser", "biopython", "--no-plot"],
    )

    main()
    captured = capsys.readouterr()

    assert "Parser: biopython" in captured.out
    assert "Liście: X, Y, Z" in captured.out
    assert "Zapis Newick: ((X,Y),Z);" in captured.out


def test_phylo_tool_invalid_newick(monkeypatch):
    """Sprawdza zgłoszenie wyjątku przy niepoprawnym napisie wejściowym."""
    monkeypatch.setattr(sys, "argv", ["phylo_tool.py", "((A,B)", "--no-plot"])

    with pytest.raises(ValueError):
        main()


def test_phylo_tool_empty_file(monkeypatch, tmp_path):
    """Sprawdza zgłoszenie wyjątku przy przekazaniu pustego pliku Newick."""
    empty_file = tmp_path / "empty.nwk"
    empty_file.write_text("   \n", encoding="utf-8")

    monkeypatch.setattr(sys, "argv", ["phylo_tool.py", str(empty_file), "--no-plot"])

    with pytest.raises(ValueError):
        main()


def test_phylo_tool_relabel_missing_leaf(monkeypatch, capsys):
    """Sprawdza zachowanie programu przy próbie zmiany etykiety nieistniejącego liścia."""
    monkeypatch.setattr(
        sys,
        "argv",
        ["phylo_tool.py", "((A,B),C);", "--relabel", "NIE_MA", "NOWA", "--no-plot"],
    )

    main()
    captured = capsys.readouterr()

    assert "Zapis Newick: ((A,B),C);" in captured.out


def test_phylo_tool_calls_show_tree_with_custom_title(monkeypatch):
    """Sprawdza wywołanie funkcji wizualizacji z przekazanym tytułem wykresu."""
    called = {}

    def fake_show_tree(root, title):
        called["root"] = root
        called["title"] = title

    monkeypatch.setattr("phylo_tool.show_tree", fake_show_tree)
    monkeypatch.setattr(
        sys,
        "argv",
        ["phylo_tool.py", "((A,B),C);", "--title", "Testowy wykres"],
    )

    main()

    assert called["title"] == "Testowy wykres"
    assert called["root"].to_newick() == "((A,B),C);"