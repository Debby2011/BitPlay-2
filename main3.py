from collections import Counter

def oddOccuring(arr):
    freq=Counter(arr)
    return [nun for nun,count in freq.items() if count%2==1]
arr=[]
n=int(input("Enter a number of elements: "))
while(n):
    ele=int(input("enter a number: "))
    arr.append(ele)
    n-=1
result=oddOccuring(arr)
print("Elements occurring odd number of lines are:", result)    