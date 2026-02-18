def Insertion_sort(arr):
    n = len(arr)
    for i in range(1,n):
        for j in range(i,0,-1):
            if arr[j-1]>arr[j]:
                arr[j-1],arr[j]=arr[j],arr[j-1]
            else:
                break
    print(arr)

Insertion_sort([1,4,2,9,24,3,-24,-34343,0])

#The above code swaps the elements so it takes more writes

#Below code will optimize the writes

def Insertion_sort_shift(arr):
    n=len(arr)
    for i in range(1,n):
        key=arr[i]
        j=i-1
        while j>=0 and key<arr[j] :
            arr[j+1]=arr[j]
            j-=1
            
        arr[j+1]=key
    print(arr)
Insertion_sort_shift([1,4,2,9,24,3,-24,-34343,0])
