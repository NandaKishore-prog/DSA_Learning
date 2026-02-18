def bubble_sort(arr):
    n = len(arr)
    flag=True
    i=0
    while flag:
        flag=False
        for j in range(1,n-i):
            
            if arr[j] < arr[j-1]:
                arr[j], arr[j-1] = arr[j-1], arr[j]
                flag=True
        i+=1
    print(arr)

bubble_sort([1,4,2,9,24,3,-24,-34343])