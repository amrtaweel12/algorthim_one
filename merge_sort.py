import math
# p is first index(0) and r is lat index(len(A)-1)
def merge_sort(A,p, r):
    if p < r :
        q = int((r + p) / 2 )
        merge_sort(A, p, q)
        merge_sort(A, q+1, r)
        merge(A, p, q, r)
def merge(A, p, q, r):
    A_sub1_size = q - p + 1
    A_sub2__size = r - q
    L1 = [0] * (A_sub1_size + 1) # L1 will hold the copy of subarray 1
    L2 = [0] * (A_sub2__size + 1) # L2 will hold the copy of subarray 2
    for i in range(A_sub1_size):
        L1[i] = A[p + i]
    for i in range(A_sub2__size):
        L2[i] = A[q + i + 1]
    L1[A_sub1_size] = math.inf
    L2[A_sub2__size] = math.inf
    i = 0
    j = 0
    for k in range(p, r + 1):
        if(L1[i] < L2[j]):
            A[k] = L1[i]
            i += 1
        else:
            A[k] = L2[j]
            j += 1
        k+=1

def main():
    A = [205,204, 500,700 ,200]
    merge_sort(A,0, len(A) - 1)
    print(A)
main()