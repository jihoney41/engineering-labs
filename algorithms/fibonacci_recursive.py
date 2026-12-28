import time

def fib(num):
    if num == 1 or num == 2:
        return 1
    return fib(num-1) + fib(num-2)

print("### 재귀적 피보나치 수열 구하기: ###")
n = int(input("몇 번째 수열까지 출력할까요: "))
w = n//5
start = time.time()
for i in range(1,w+1):
    print(f"{str(fib(5*i-4)).rjust(8)}{str(fib(5*i-3)).rjust(8)}{str(fib(5*i-2)).rjust(8)}{str(fib(5*i-1)).rjust(8)}{str(fib(5*i)).rjust(8)}")
for i in range(5*w+1,n+1):
    print(f"{str(fib(i)).rjust(8)}", end="")
end = time.time()
print(f"\n수행시간: {(end-start)}초")
