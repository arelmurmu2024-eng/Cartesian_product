class Sets:

    def cartesian_product(self, *lists):
        self.lists = lists
        cartesian_product = []
        P = self.lists

        # Backtracking
        def backtrack(idx, comb):

            if idx == len(P):
                cartesian_product.append(comb[:])
                return

            for n in P[idx]:
                comb.append(n)
                backtrack(idx+1, comb)
                comb.pop()

        backtrack(0,[])

        return cartesian_product

#s1 = Sets()
#print(len(s1.cartesian_product([1,2,3,4], [1, 5, 9, 11, 15, 16])))