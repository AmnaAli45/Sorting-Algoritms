def mergeSort(arr,start,end):
    mid = int(start + ((end - start)/2))
    if start < end :
        mergeSort(arr,start,mid) #Left Half Division
        mergeSort(arr,mid + 1, end) #Right Half Division
        merge(arr,start,mid,end) #Merge Step
    return arr

def merge(arr,start,mid,end):
    temp=[]
    i = start # to track left halif array
    j = mid +1 # to track right half array

    while i <= mid and j <= end :
        if arr[i] <= arr[j]:
            temp.append(arr[i])
            i += 1
        else:
            temp.append(arr[j])
            j += 1
    
    while i <= mid :
        temp.append(arr[i])
        i += 1
    while j <= end:
        temp.append(arr[j])
        j += 1
    
    for indx in range (len(temp)):
        arr[start+indx] = temp[indx]

arr=[12,31,25,8,32,17]
print("-----------------Unsorted Array -------------")
print(arr)
print("-----------------Sorted Array -------------")
print(mergeSort(arr,0,len(arr)-1))



