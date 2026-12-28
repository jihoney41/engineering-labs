import time

def Fib(num):
    if num == 1 or num == 2:
        return 1
    a = 1
    b = 1
    for i in range(num-2):
        a, b = b, a+b
    return b

print("### 비재귀적 피보나치 수열 구하기: ###")
n = int(input("몇 번째 수열까지 출력할까요: "))
w = n//5
start = time.time()
for i in range(1,w+1):
    print(f"{str(Fib(5*i-4)).rjust(8)}{str(Fib(5*i-3)).rjust(8)}{str(Fib(5*i-2)).rjust(8)}{str(Fib(5*i-1)).rjust(8)}{str(Fib(5*i)).rjust(8)}")
for i in range(5*w+1,n+1):
    print(f"{str(Fib(i)).rjust(8)}", end="")
end = time.time()
print(f"\n수행시간: {start} {end} {(end-start)}초")
