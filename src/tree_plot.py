import networkx as nx
import plotly.graph_objects as go


def _assign_positions(node, depth=0, positions=None, leaf_counter=None):
    """Oblicza współrzędne (x, y) dla każdego węzła drzewa."""
    if positions is None:
        positions = {}
    if leaf_counter is None:
        leaf_counter = [0]

    if node.is_leaf():
        # ułożenie kolejnych liści w pionie (y) i zapisanie ich poziomu zagłębienia w poziomie (x)
        positions[id(node)] = (depth, leaf_counter[0])
        leaf_counter[0] += 1
        return positions[id(node)][1]

    # umieszczenie węzła wewnętrznego w pionie pomiędzy jego dziećmi
    child_y_coords = []
    for child in node.children:
        y = _assign_positions(child, depth + 1, positions, leaf_counter)
        child_y_coords.append(y)

    # ustalenie pionowej pozycji węzła jako średniej wysokości jego dzieci
    avg_y = sum(child_y_coords) / len(child_y_coords)
    positions[id(node)] = (depth, avg_y)
    return avg_y


def build_networkx_graph(root):
    """Tworzy obiekt grafu NetworkX i słownik pozycji węzłów na podstawie drzewa Node."""
    graph = nx.DiGraph()
    positions = {}
    _assign_positions(root, depth=0, positions=positions)

    def _traverse(node):
        """Przechodzi rekurencyjnie po drzewie, dodając węzły i krawędzie do grafu NetworkX."""
        node_id = id(node)
        label = node.label if node.label else ""
        graph.add_node(node_id, label=label, is_leaf=node.is_leaf())

        for child in node.children:
            child_id = id(child)
            _traverse(child)
            graph.add_edge(node_id, child_id)

    _traverse(root)
    return graph, positions


def create_tree_figure(root, title="Drzewo filogenetyczne"):
    """Buduje interaktywny wykres drzewa filogenetycznego w Plotly."""
    graph, positions = build_networkx_graph(root)

    # wyznaczenie współrzędnych krawędzi
    edge_x = []
    edge_y = []
    for parent_id, child_id in graph.edges():
        x0, y0 = positions[parent_id]
        x1, y1 = positions[child_id]
        # rysowanie krawędzi pod kątem prostym (klasyczny kladogram)
        edge_x.extend([x0, x0, x1, None])
        edge_y.extend([y0, y1, y1, None])

    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        line=dict(color="#555555", width=2),
        hoverinfo="none",
    )

    # przygotowanie współrzędnych, etykiet i kolorów węzłów
    node_x = []
    node_y = []
    node_labels = []
    node_colors = []

    for node_id, data in graph.nodes(data=True):
        x, y = positions[node_id]
        node_x.append(x)
        node_y.append(y)
        node_labels.append(data["label"])
        # wyróżnienie liści innym kolorem niż węzłów wewnętrznych
        node_colors.append("#2a9d8f" if data["is_leaf"] else "#264653")

    node_trace = go.Scatter(
        x=node_x,
        y=node_y,
        mode="markers+text",
        text=node_labels,
        textposition="middle right",
        marker=dict(size=10, color=node_colors),
        hoverinfo="text",
    )

    fig = go.Figure(data=[edge_trace, node_trace])
    fig.update_layout(
        title=title,
        showlegend=False,
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        plot_bgcolor="white",
        margin=dict(l=40, r=80, t=50, b=40),
    )
    return fig


def show_tree(root, title="Drzewo filogenetyczne"):
    """Wyświetla drzewo filogenetyczne w przeglądarce."""
    fig = create_tree_figure(root, title=title)
    fig.show()