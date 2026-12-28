import random
import time

def selectionSort(A,n): #선택 정렬
    for i in range(n-1):# n-1번 반복한다.
        smallest = i
        for j in range(i+1,n):
            if A[j] < A[smallest]:
                smallest = j #가장 작은 수의 위치를 찾는다.
        A[i], A[smallest] = A[smallest], A[i] #가장 앞으로 간다.

def bubbleSort(A,n): #버블 정렬
    for i in range(n-1):# n-1번 반복한다.
        state = True
        for j in range(n-1,i,-1): #뒤에서부터 시작
            if A[j] < A[j-1]: #자신보다 앞의 수가 더 크면
                A[j], A[j-1] = A[j-1], A[j] #둘이 교환한다.
                state = False #자신의 앞에 더 큰 숫자가 있다.
        # print(f"{A},{state}") ->과정을 알 수 있음
        # 바꾼 수가 움직이면 결국 가장 작은 수가 맨 앞으로 온다.
        if state == True:
        # for 문에서 한번도 자신 앞의 숫자가 자신보다 큰수를 만나지 않았다면
        # 정렬 되었으므로 끝낸다.
            return

def InsertionSort(A,n): #삽입 정렬
    for i in range(1,n): #n-1번 반복
        j = i-1 #j는 temp가 들어갈 위치
        temp = A[i] #A[0]은 정렬돼서 시작
        while j>=0 and temp < A[j]:
            #j가 -1이라면 정렬끝. temp가 위치값보다 작다면
            # 해당 위치가 temp가 들어갈 자리
            A[j+1] = A[j] # 한칸씩 밀기
            j-=1
            #print(f"{A}, 위치:{j}, temp={temp}")->과정 보기
        A[j+1] = temp


def intervalSort(A,k,n,interval): #쉘 정렬의 삽입 정렬 과정 동일
    for i in range(k+interval,n, interval):
        j = i -interval
        temp = A[i]
        while j >=0 and temp < A[j] :
            A[j+interval] = A[j]
            j -= interval
        A[j+interval] = temp

def ShellSort(A,n): #쉘 정렬
    interval = n // 2   #쉘의 단위(갈수록 작아진다.)
    while interval>=1:  #쉘이 점점 작아져 1보다 작아지면 종료
        for i in range(interval):   #쉘의 단위만큼 반복
            intervalSort(A,i,n,interval)
        interval = interval // 2    #쉘이 반씩 줄임

def Partition(A,first,last):
    pivot = A[last]
    #pivot의 기준으로 큰 값과 작은 값으로 나누어진다.
    #quick가 한번씩 실행될 때마다 pivot의 위치가 하나씩 정해짐
    i = first -1   #pivot
    for j in range(first,last):
        if A[j]<= pivot: #pivot보다 값이 작으면
            i += 1
            A[i],A[j] = A[j],A[i]
            #pivot 앞으로 가게 된다.
    #print(f"전{A},{i+1},{last}") ->과정보기
    A[i+1], A[last] = A[last], A[i+1]
    #pivot를 pivot의 위치로 옮긴다.
    #print(f"후{A},{i+1},{last}") ->과정보기
    return i+1

def Quick_Sort(A,first,last):
    if first < last:
        mid = Partition(A,first,last)
        #mid=pivot은 위치가 정해졌으므로
        Quick_Sort(A,first,mid-1)
        Quick_Sort(A,mid+1,last)

def merge(A,first,mid,last):
    i= first
    j= mid+1
    t= 0 #temp의 버퍼 원래는 first
    temp = list(range(last+1))
    while i<=mid and j<=last:
        if A[i]<=A[j]:
            temp[t] = A[i]
            i+=1
        else:
            temp[t] = A[j]
            j+=1
        t+=1
    #정렬된 두 리스트를 첫 원소들을 비교해서 순서대로 temp에 넣는다.
    while i<=mid:
        temp[t] = A[i]
        t+=1
        i+=1
    while j<=last:
        temp[t] = A[j]
        t+=1
        j+=1
    #만약 하나의 리스트가 다 temp에 들어가면 나머지 리스트도 그대로 넣는다.
    i =first
    t =0
    while i <= last:
        A[i] = temp[t]
        i+=1
        t+=1
    #원래 A리스트에 temp를 넣는다.

def mergeSort(A,first,last):
    if first<last:
        mid = (first+last)//2
        mergeSort(A,first,mid)
        mergeSort(A,mid+1,last)
        merge(A,first,mid,last)
        #리스트를 1개의 원소를 가진 리스트로 분할하고
        #1개의 원소를 가진 리스트는 정렬됨
        #병합(merge)하는 과정에서 맨 앞의 원소를 비교하고
        #temp에 넣으면서 병합하면서 정렬됨
        #병합이 끝나면 원래 리스트가 정렬됨

def agorithmsEval(choice,num) ->None:
    a=[]
    while len(a)<num:
        a.append(random.randint(0,99))
    start = time.time()
    if choice == 1: #선택 정렬
        selectionSort(a, num)
        print("선택 정렬 : ",end ="")
    elif choice == 2: #버블 정렬
        bubbleSort(a, num)
        print("버블 정렬 : ",end ="")
    elif choice == 3: #삽입 정렬
        InsertionSort(a, num)
        print("삽입 정렬 : ",end ="")
    elif choice == 4: #쉘 정렬
        ShellSort(a, num)
        print("쉘 정렬 : ",end ="")
    elif choice == 5: #퀵 정렬
        Quick_Sort(a, 0, num-1)
        print("퀵 정렬 : ",end ="")
    elif choice == 6: #병합 정렬
        mergeSort(a, 0, num-1)
        print("병합 정렬 : ",end ="")
    else:
        return None
    end = time.time()
    print(f"{end-start}초")

agorithmsEval(1,3000)
agorithmsEval(2,3000)
agorithmsEval(3,3000)
agorithmsEval(4,3000)
agorithmsEval(5,3000)
agorithmsEval(6,3000)
print("끝")
