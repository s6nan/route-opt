class NetworkGraph:
    def __init__(self, directed = False):
        self.directed = directed
        self.adj_list = {}
    
    # Düğüm / router ekleme
    def add_node(self, node):
        if node not in self.adj_list:
            self.adj_list[node] = []
    
    # Kenar ekleme fonksiyonu
    def add_edge(self, a, b, weight):
        self.add_node(a)
        self.add_node(b)
        
        for edge in self.adj_list[a]:
            if edge[0] == b:
                edge[1] = weight
                break
        
        else:
            self.adj_list[a].append([b,weight])
        
        if not self.directed:
            for edge in self.adj_list[b]:
                if edge[0] == a:
                    edge[1] = weight
                    break
            else:
                self.adj_list[b].append([a, weight])

    # Komşu listesini çağırma fonksiyonu.
    def get_neighbors(self, node):
        if node in self.adj_list:
            return self.adj_list[node]
        else:
            return []

    # Algoritmalarda kullanmak için düğüm isimleri listesi döndürür
    def get_nodes(self):
        return list(self.adj_list.keys())

    # Tüm düğümlerin kendisini, komşularını ve ağırlıklarını döndürür
    def get_edges(self):
        rlist = []
        for node in self.adj_list:
            for neighbour, weight in self.adj_list[node]:
                rlist.append([node, neighbour, weight])
        return rlist
    
def create_sample_network():
    graph = NetworkGraph(directed=False)

    # Pahalı adım
    graph.add_edge("R1", "R8", 25)

    # Alternatif adımlar
    graph.add_edge("R1", "R2", 4)
    graph.add_edge("R1", "R3", 10)
    graph.add_edge("R2", "R3", 2)
    graph.add_edge("R2", "R4", 5)
    graph.add_edge("R3", "R5", 3)
    graph.add_edge("R4", "R5", 1)
    graph.add_edge("R4", "R6", 8)
    graph.add_edge("R5", "R6", 2)
    graph.add_edge("R5", "R7", 7)
    graph.add_edge("R6", "R8", 3)
    graph.add_edge("R7", "R8", 1)

    return graph