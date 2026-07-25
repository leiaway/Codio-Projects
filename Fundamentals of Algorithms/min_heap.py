import copy 

class MinHeap: 
    def __init__(self, A): 
        self.A = A.copy()
        self.heapsize = len(A)
        self.build_min_heap(self.A) #implements the last method
    
    # Please do not modify this method.
    def get_heapsize(self):
        return self.heapsize

    # Please do not modify this method.
    def get(self, i): 
        if (i < 0) or (i >= self.heapsize):
            return "invalid index"
        else: 
            return self.A[i]
    
    # Please do not modify the code below. 
    def get_heap(self):
        return self.A[:self.heapsize]

    def __repr__(self): 
        return ", ".join([str(i) for i in self.A])

    def __str__(self): 
        return ", ".join([str(i) for i in self.A])

    # Write your code below
    #Returns the index of the left child for a node indexed at i.
    def left(self, i): 
        if (i < 0) or (i >= len(self.A)):
            return "invalid index"
        return 2 * i + 1
 
        
    #Returns the index of the parent for a node indexed at i. 
    def parent(self, i): 
        if i == 0:
            return "no parent"
        else:
            return i//2 if i % 2 else i//2 - 1
        # if i > 0:
        #     return(i-1) // 2 
        # else:
        #     return #returns none


    #Returns the index of the right child for a node indexed at i.  
    def right(self, i):
        if (i < 0) or (i >= len(self.A)):
            return "invalid index"
        return 2 * i + 2


    def min_heapify(self, i): 
        '''
        min-heapifies at a particular index in the heap. 
        it assumes thatthe children rooted at i are already min-heaps.

        Parameter:
        i : index, 0 <= i <= heapsize - 1
        '''
        # smallest = i
        l_child = self.left(i)
        r_child = self.right(i)

        if (l_child <= self.heapsize - 1) and self.A[l_child] < self.A[i]:
            smallest = l_child
        else: 
            smallest = i 

        if (r_child <= self.heapsize - 1) and self.A[r_child] < self.A[smallest]:
            smallest = r_child

        if smallest != i:
            self.A[i], self.A[smallest] = self.A[smallest], self.A[i]
            self.min_heapify(smallest)

    def build_min_heap(self, new_arr): 
        """
        builds a min-heap from input array . 

        Parameters:
        new_arr : an input array, which may neither be sorted nor min-heapified. 
        """
        self.A = new_arr.copy()
        self.heapsize = len(new_arr)
        for i in range((self.heapsize // 2) - 1, - 1, -1):
            self.min_heapify(i)

    

