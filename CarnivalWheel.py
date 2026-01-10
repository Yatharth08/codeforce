def solve():
    t = int(input())
    for _ in range(t):
        l,a,b = list(map(int, input().split()))
        arr = set()
        k=0
        while True:
            res = (a + k * b) % l
            if res in arr:
                break
            arr.add(res)
            k+=1
        print(max(arr))

if __name__ == "__main__":
    solve()