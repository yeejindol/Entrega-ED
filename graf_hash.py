class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        
        self.vertices_dict = {}
        if ln and lv and lp:
            for i in range(len(ln)):
                self.insert_vertex(ln[i])
            for i in range(len(lv)):
                self.insert_edge(lv[i][0], lv[i][1], lp[i])

    def insert_vertex(self, x) -> None:
        self.vertices_dict[x] = {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n1 not in self.vertices_dict:
            self.insert_vertex(n1)
        if n2 not in self.vertices_dict:
            self.insert_vertex(n2)
        self.vertices_dict[n1][n2] = p
        self.vertices_dict[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self.vertices_dict:
            self.vertices_dict[n1].pop(n2, None)
        if n2 in self.vertices_dict:
            self.vertices_dict[n2].pop(n1, None)

    def remove_vertex(self, x) -> None:
        self.vertices_dict.pop(x, None)
        for v in self.vertices_dict:
            self.vertices_dict[v].pop(x, None)

    def has_edge(self, n1, n2) -> bool:
        return n1 in self.vertices_dict and n2 in self.vertices_dict[n1]

    def weight(self, n1, n2):
        if n1 in self.vertices_dict and n2 in self.vertices_dict[n1]:
            return self.vertices_dict[n1][n2]
        return None

    def degree(self, x) -> int:
        if x in self.vertices_dict:
            return len(self.vertices_dict[x])
        return 0

    def num_vertices(self) -> int:
        return len(self.vertices_dict)

    def num_edges(self) -> int:
        count = 0
        for v in self.vertices_dict:
            count += len(self.vertices_dict[v])
        return count // 2

    def vertices(self):
        return self.vertices_dict.keys()

    def edges(self, x):
        if x in self.vertices_dict:
            return self.vertices_dict[x].keys()
        return None

if __name__ == '__main__' :
    
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
             [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
             [1585, 511])

    print(g.has_edge("Pl. Sants", "Sants Est."))   # retorna True 고쳐야함
    print(g.weight("Sants Est.", "Pl. Sants"))     # retorna 1585
    print(g.degree("Pl. Sants"))                   # retorna 2 고쳐야함

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")       # sense pes: pes 1
    print(g.weight("Esp.", "Hostafr."))            # retorna 1 고쳐야함
    print(g.num_edges())                           # retorna 3
    print(sorted(g.edges("Hostafr.")))             # retorna ['Esp.', 'Pl. Sants'] 고쳐야함

    g.remove_vertex("Pl. Sants")
    print(g.has_edge("Sants Est.", "Pl. Sants"))   # retorna False
    print(g.num_edges())                           # retorna 1
    print(g.degree("Sants Est."))                  # retorna 0
    print(sorted(g.vertices()))                    # retorna ['Esp.', 'Hostafr.', 'Sants Est.']