class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        """
        union find method:
        """
        par = [i for i in range(n)]
        size = [1] * n

        def find(curr):
            while par[curr] != curr:   
                par[curr] = par[par[curr]]
                curr = par[curr]
            return curr

        def union(n1, n2):
            par1 = find(n1)
            par2 = find(n2)
            if size[par1] >= size[par2]:
                par[par2] = par1
                size[par1] += size[par2]
            else:
                par[par1] = par2
                size[par2] += size[par1]

        for n1, n2 in edges:
            union(n1, n2)

        return len({find(i) for i in range(n)})