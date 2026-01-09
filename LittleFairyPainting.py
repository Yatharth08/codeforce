def solve():
    n = int(input())
    for _ in range(n):
        l = int(input())
        arr = list(map(int, input().split()))
        s = set(arr)
        c = len(s)
        while c not in s:
            s.add(c)
            c += 1

        print(c)
if __name__ == "__main__":
    solve()