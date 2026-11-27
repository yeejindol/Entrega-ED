import copy

class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self._nodes =  copy.deepcopy(ln)
        self._numNodes = len(ln)
        self._matriuAdj = [ [0] * self.numNodes for j in range(self._numNodes)]
        self._numEdges = 0

        if lp == []:
            self._ponderat = 0
            for v in lv:
                indNode1 = self._nodes.index(v[0])
                indNode2 = self._nodes.index(v[1])
                self.insert_edge(indNode1,indNode2)
        else:
            self._ponderat = 1
            for v,p in zip(lv,lp):
                indNod1 = self._nodes.index(v[0])
                indNod2 = self._nodes.index(v[1])
                self.insert_edge(indNod1,indNod2,p)

    def insert_vertex(self, x) -> None:


    def insert_edge(self, n1, n2, p=1) -> None:


    def remove_edge(self, n1, n2) -> None:
        pass

    def remove_vertex(self, x) -> None:
        pass

    def has_edge(self, n1, n2) -> bool:
        pass

    def weight(self, n1, n2):
        pass

    def degree(self, x) -> int:
        pass

    def num_vertices(self) -> int:
        pass

    def num_edges(self) -> int:
        pass

    def vertices(self):
        pass

    def edges(self, x):
        pass

if __name_ == '__main__' :
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
             [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
             [1585, 511])
    g.has_edge("Pl. Sants", "Sants Est.")   # retorna True
    g.weight("Sants Est.", "Pl. Sants")     # retorna 1585
    g.degree("Pl. Sants")                   # retorna 2

    g.insert_vertex("Esp.")
    g.insert_edge("Hostafr.", "Esp.")       # sense pes: pes 1
    g.weight("Esp.", "Hostafr.")            # retorna 1
    g.num_edges()                           # retorna 3
    sorted(g.edges("Hostafr."))             # retorna ['Esp.', 'Pl. Sants']

    print(g.edges("Hostafr."))

    g.remove_vertex("Pl. Sants")
    g.has_edge("Sants Est.", "Pl. Sants")   # retorna False
    g.num_edges()                           # retorna 1
    g.degree("Sants Est.")                  # retorna 0
    sorted(g.vertices())                    # retorna ['Esp.', 'Hostafr.', 'Sants Est.']