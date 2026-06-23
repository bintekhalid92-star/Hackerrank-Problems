def average(array):
    array=set(array)
    n=len(array)
    mean=0
    total=0
    for i in array:
        total=total+i
    mean=total / n
    mean=f"{mean:.3f}"
    return mean
    # your code goes here

if __name__ == '__main__':
    n = int(input())
    arr = list(map(int, input().split()))
    result = average(arr)
    print(result)