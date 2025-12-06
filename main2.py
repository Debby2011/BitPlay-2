def oddOccuring(arr):
    res=0
    for element in arr:
        res ^= element
    return res
arr=[]
n=int(input("Enter number of elements: "))
while (n):
    ele=int(input("Enter a number: "))
    arr.append(ele)
    n-=1
print("The odd occuring element is:", oddOccuring(arr))    
