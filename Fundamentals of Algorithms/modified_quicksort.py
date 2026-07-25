"""
You are required to write a quicksort, which sorts an input array in non-increasing order. 
Eg. A = [12, 2, 8, 13, 10, 14, 5, 6, 20, 9]
Expected Output = [20, 14, 13, 12, 10, 9, 8, 6, 5, 2]
"""

def partition(A, p, r):
    """
    This procedure partitions an array based on the pivot value index at r. 
    Here, 0 <= p <= r <= len(A) - 1. 
    
    Paramters: 
    A : input array 
    p : start index of a subarray ranging from A[p:r] 
    r: end index of a subarray ranging from A[p:r]

    Returns:

    index, m, where the pivot is dropped such that A[k] <= A[m] for all k <= m, and A[i] > A[m] for all i > m. 
    """
    pivot = A[r] #the last element in the array
    i = p - 1 #ptr for the greatest element
 
    for j in range(p,r):
        if A[j] > pivot: #if the current index is greater than the pivot
            i += 1 # go to the next index in the array
            A[i], A[j] = A[j], A[i] #swaps the indices by moving the greater elem to the left of the pivot


    A[i + 1], A[r] = A[r], A[i + 1] #swaps the pivot w/ the elem at i + 1
    return i + 1 #returns the partitioning index


def quicksort(A, p, r):
    """
    This method performs quicksort on a subarray A[p:r]. 
    Therefore, in order to sort the entire array, we call quicksort(A, 0, len(A)-1). 
    """
    if p < r:
        m = partition(A, p, r) #partitions array A
        quicksort(A, p, m - 1) #sorts the left subarray
        quicksort(A, m + 1, r) #sorts the right subarray


# DO NOT MODIFY THE CODE BELOW 
if __name__ == '__main__':
    A = list(map(int, input().split(', ')))
    quicksort(A, 0, len(A) - 1)
    print(A)
