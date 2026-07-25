from min_heap import MinHeap

class MinPriorityQueue: 
    def __init__(self, A): 
        self.minheap = MinHeap([])
        self.minheap.build_min_heap(A)
    
    # Please do not modify this method.
    def get_heap(self):
        return self.minheap.get_heap()

    # Please do not modify this method.
    def empty(self):
        return self.minheap.get_heapsize() == 0

    # Please do not modify this method.
    def __repr__(self): 
        if self.empty():
            return "queue is empty"
        return ", ".join([str(i) for i in self.minheap.A[:self.minheap.heapsize]])

    # Please do not modify this method.
    def __str__(self): 
        if self.empty():
            return "queue is empty"
        return ", ".join([str(i) for i in self.minheap.A[:self.minheap.heapsize]])

    #Returns the minimum key in the heap.
    def heap_minimum(self): 
        if self.empty():
            return "heap underflow"
        return self.minheap.A[0]
         
         
    def heap_extract_minimum(self):
        """
        This method extracts the key with the minimum value, 
        and also maintain the min-heap property.
        This method should return "heap underflow" if heap is already empty.
        """
        if self.empty():
            return "heap underflow"
        
        min_value = self.minheap.A[0] #gets the min value of the heap
        self.minheap.A[0] = self.minheap.A[self.minheap.heapsize - 1] #heapifies the last elem to the root
        self.minheap.heapsize -= 1 #decrement the heapsize
        self.minheap.min_heapify(0)
        return min_value
        
    
    def heap_decrease_key(self, i, key): 
        """
        This method updates a key at a particular index, i, only when the key decreases. 
        If the updated key value is already higher current key, 
        it should print out "new key is larger than current key"
        """
        if key > self.minheap.A[i]:
            print("new key is larger than current key")
            # return
            
        self.minheap.A[i] = key #key is set to the new value
        while i > 0 and self.minheap.A[self.minheap.parent(i)] > self.minheap.A[i]: #move key up tree
            self.minheap.A[i], self.minheap.A[self.minheap.parent(i)] = self.minheap.A[self.minheap.parent(i)], self.minheap.A[i] #swap with parent until min heap is accomplished
            i = self.minheap.parent(i)
    
    #inserts a new key to the min-heap. 
    def min_heap_insert(self, key): 
        self.minheap.heapsize += 1 #increments the heapsize
        if self.minheap.heapsize > len(self.minheap.A): #if the current heapsize is greater than the length of the array...
            self.minheap.A.append(float('inf')) #append a new elem to increase heapsize capacity
        else:
            self.minheap.A[self.minheap.heapsize - 1] = float('inf') #sets new key to infinity
        self.heap_decrease_key(self.minheap.heapsize -1, key) #decreases key to the new value
         

    
