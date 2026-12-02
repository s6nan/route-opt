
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