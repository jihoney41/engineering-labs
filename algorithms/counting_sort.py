import random
def countingSort(A)-> None:
    Max = max(A)                    #A에서 가장 큰 수를 Max에 저장
    B = list(range(Max+1))          #B는 개수를 저장할 리스트로 원소의 개수는 Max+1(0부터 Max까지)
    for i in range(Max+1):          #B 리스트의 모든값을 0으로 고친다.
        B[i] = 0
    for j in range(len(A)):         #B에 해당하는 곳에 A의 모든 리스트에서 B의 해당하는
        B[A[j]] += 1                #값이 나올 때마다 1을 더해준다. (A 리스트의 숫자들 개수 세기)
    for i in range(1,Max+1):        #숫자가 세어진 B의 리스트에 B의 누적합 계산값을 넣는다.
        B[i] = B[i]+B[i-1]
    C = list(range(len(A)))         #A와 같은 개수를 가진 C리스트를 생성한다.
    for j in range(len(A)):         #C리스트의 모든값을 0으로 고친다.
        C[j] = 0
    for j in range(len(A)-1,-1,-1): #뒤에서부터 A의 리스트에 해당하는 값을 C의 리스트 위치에 넣는다.
        C[B[A[j]]-1] = A[j]
        B[A[j]] -=1
        #print(f"{C}") -> 분류되는 과정을 볼 수 있다.
    for j in range(len(A)):         #A리스트에 C리스트 값을 넣는다.
        A[j] = C[j]
    return None
a=[]
while len(a)<15:                        #리스트에 15개 무작위 수 생성
    a.append(random.randint(1,99))
print(f"{a}")
countingSort(a)
print(f"{a}")
