class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        
        self._out = {}
        self._num_edges = 0

        if ln is not None:
            for x in ln:
                self.insert_vertex(x)

        if lv is None:
            lv = []
        
        if lp is None or len(lp) == 0:
            for i in range(len(lv)):
                self.insert_edge(lv[i][0], lv[i][1])
        else:
            for i in range(len(lv)):
                self.insert_edge(lv[i][0], lv[i][1], lp[i])

    def insert_vertex(self, x) -> None:
        if x not in self._out:
            self._out[x] = {}
    def insert_edge(self, n1, n2, p=1) -> None:
        
        if n2 not in self._out[n1]:
            self._num_edges += 1
        
        self._out[n1][n2] = p
        self._out[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if n1 in self._out and n2 in self._out[n1]:
            del self._out[n1][n2]
            del self._out[n2][n1]
            self._num_edges -= 1

    def remove_vertex(self, x) -> None:
        if x in self._out:
            for neighbor in list(self._out[x].keys()):
                self.remove_edge(x, neighbor)
            del self._out[x]

    def has_edge(self, n1, n2) -> bool:
        return n1 in self._out and n2 in self._out[n1]

    def weight(self, n1, n2):
        if n1 in self._out and n2 in self._out[n1]:
            return self._out[n1][n2]
        return None

    def degree(self, x) -> int:
        if x in self._out:
            return len(self._out[x])
        return 0

    def num_vertices(self) -> int:
        return len(self._out)

    def num_edges(self) -> int:
        return self._num_edges

    def vertices(self):
        return self._out.__iter__()

    def edges(self, x):
        return self._out[x].__iter__()

if __name__ == '__main__' :
    
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
             [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
             [1585, 511])

    print(g.has_edge("Pl. Sants", "Sants Est."))   # retorna True 
    print(g.weight("Sants Est.", "Pl. Sants"))     # retorna 1585
    print(g.degree("Pl. Sants"))                   # retorna 2 

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")       # sense pes: pes 1
    print(g.weight("Esp.", "Hostafr."))            # retorna 1 
    print(g.num_edges())                           # retorna 3
    print(sorted(g.edges("Hostafr.")))             # retorna ['Esp.', 'Pl. Sants'] 

    g.remove_vertex("Pl. Sants")
    print(g.has_edge("Sants Est.", "Pl. Sants"))   # retorna False
    print(g.num_edges())                           # retorna 1
    print(g.degree("Sants Est."))                  # retorna 0
    print(sorted(g.vertices()))                    # retorna ['Esp.', 'Hostafr.', 'Sants Est.']