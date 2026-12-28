def binarySearch(A,first,last,key):
  mid = (first + last) // 2  #중간 위치를 넣음
  if first > last:          #찾는 값이 없어 None을 리턴
    return None
  if key == A[mid]:         #찾는 값을 찾아 해당 위치를 리턴
    return mid
  elif key < A[mid]:        #키가 중간위치의 값보다 작으면 중간값 아래에 있으므로 last를 mid-1로 바꾸어 호출
    return binarySearch(A,first,mid-1,key)
  elif key > A[mid]:        #키가 중간위치의 값보다 크면 중간값 위에 있으므로 first를 mid+1로 바꾸어 호출
    return binarySearch(A,mid+1,last,key)

def BinarySearch(A,first,last,key):
  while (first<=last):
    mid = (first + last) // 2
    if key == A[mid]:
      return mid
    if key < A[mid]:
      last = mid-1
    if key > A[mid]:
      first = mid+1
  return None


a = [5,9,13,17,21,28,37,46,55,88]
print(f"원시 데이터: {a}") #원래 a의 리스트
while True:
  key = int(input("검색 데이터 입력(검색 종료: 0) : "))
  if key ==0: #0이면 종료
    break
  num = BinarySearch(a,0,len(a)-1,key) #값을 찾으면 값의 위치를 받음
  if num == None: #찾지 못해 None을 받음
    print("검색한 데이터가 존재하지 않습니다.")
  else: #찾아서 num의 위치를 받음
    print(f"검색된 데이터: {num+1}번째 {a[num]}")
