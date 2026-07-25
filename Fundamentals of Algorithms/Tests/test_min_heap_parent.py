# Testing min_heapify
import sys
sys.path.insert(0, '/home/codio/workspace/')
from min_heap import MinHeap

if __name__ == '__main__':
    arr = list(map(int, input().split(', ')))
    h = MinHeap(arr)
    index = int(input())
    print(h.parent(index))
