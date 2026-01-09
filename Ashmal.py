def solve():
    n = int(input())
    for _ in range(n):
        l = int(input())
        arr = input().split()
        s = arr[0]

        for i in range(1,l):
            s = min(s + arr[i], arr[i] + s)
        print(s)

if __name__ == "__main__":
    solve()