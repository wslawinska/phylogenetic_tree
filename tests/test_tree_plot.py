import plotly.graph_objects as go
from src.tree_model import Node
from src.tree_plot import build_networkx_graph, create_tree_figure


def _create_sample_tree():
    """Tworzy przykładowe drzewo z trzema liśćmi."""
    leaf_a = Node(label="A")
    leaf_b = Node(label="B")
    leaf_c = Node(label="C")
    internal = Node(label="AB", children=[leaf_a, leaf_b])
    root = Node(label="Root", children=[internal, leaf_c])
    return root, internal, leaf_a, leaf_b, leaf_c


def test_build_networkx_graph_structure():
    """Sprawdza poprawność liczby węzłów, krawędzi oraz ich etykiet w grafie."""
    root, internal, leaf_a, leaf_b, leaf_c = _create_sample_tree()
    graph, positions = build_networkx_graph(root)

    # weryfikacja liczby węzłów i krawędzi w grafie
    assert graph.number_of_nodes() == 5
    assert graph.number_of_edges() == 4
    assert len(positions) == 5

    # weryfikacja oznaczania liści i etykiet
    assert graph.nodes[id(leaf_a)]["is_leaf"] is True
    assert graph.nodes[id(leaf_a)]["label"] == "A"
    assert graph.nodes[id(internal)]["is_leaf"] is False


def test_assign_positions_coordinates():
    """Sprawdza poprawność wyznaczania współrzędnych (x, y) węzłów."""
    root, internal, leaf_a, leaf_b, leaf_c = _create_sample_tree()
    _, positions = build_networkx_graph(root)

    # sprawdzenie pozycji poziomych (głębokości w drzewie)
    assert positions[id(root)][0] == 0
    assert positions[id(internal)][0] == 1
    assert positions[id(leaf_c)][0] == 1
    assert positions[id(leaf_a)][0] == 2
    assert positions[id(leaf_b)][0] == 2

    # sprawdzenie pozycji pionowych liści i węzła wewnętrznego
    assert positions[id(leaf_a)][1] == 0
    assert positions[id(leaf_b)][1] == 1
    assert positions[id(internal)][1] == 0.5
    assert positions[id(leaf_c)][1] == 2


def test_create_tree_figure():
    """Sprawdza poprawność generowania obiektu wykresu w bibliotece Plotly."""
    root, _, _, _, _ = _create_sample_tree()
    fig = create_tree_figure(root, title="Testowy kladogram")

    # weryfikacja typu obiektu wykresu, tytułu i warstw danych
    assert isinstance(fig, go.Figure)
    assert fig.layout.title.text == "Testowy kladogram"
    assert len(fig.data) == 2


def test_single_node_tree():
    """Sprawdza działanie wizualizacji dla drzewa składającego się tylko z jednego węzła."""
    single_node = Node(label="OnlyNode")
    graph, positions = build_networkx_graph(single_node)

    # weryfikacja pojedynczego wierzchołka bez krawędzi w punkcie (0,0)
    assert graph.number_of_nodes() == 1
    assert graph.number_of_edges() == 0
    assert positions[id(single_node)] == (0, 0)
    assert graph.nodes[id(single_node)]["is_leaf"] is True


def test_unlabeled_nodes():
    """Sprawdza poprawność obsługi węzłów pozbawionych etykiet."""
    leaf_1 = Node()
    leaf_2 = Node()
    root = Node(children=[leaf_1, leaf_2])

    graph, _ = build_networkx_graph(root)
    fig = create_tree_figure(root)

    # zamiana braku etykiety na pusty ciąg znaków w grafie i na wykresie
    assert graph.nodes[id(root)]["label"] == ""
    assert graph.nodes[id(leaf_1)]["label"] == ""
    assert all(label == "" for label in fig.data[1].text)


def test_polytomy_node_position():
    """Sprawdza wyznaczanie pozycji węzła z trzema dziećmi (polytomia)."""
    c1 = Node(label="C1")
    c2 = Node(label="C2")
    c3 = Node(label="C3")
    root = Node(label="Root", children=[c1, c2, c3])

    _, positions = build_networkx_graph(root)

    # ustalenie wysokości rodzica jako średniej z trzech liści: (0 + 1 + 2) / 3 = 1.0
    assert positions[id(root)] == (0, 1.0)