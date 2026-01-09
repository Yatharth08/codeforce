def solve():
    t = int(input())
    for _ in range(t):
        l, k = map(int, input().split())
        s = list(input())
        awake_until = 0
        sleep = 0
        for i in range(l):
            if i < awake_until:
                if s[i] == '1':
                    awake_until = max(awake_until, i + k + 1)
                continue
            if s[i] == '1':
                awake_until = i + k + 1
            else:
                sleep += 1
        print(sleep)
if __name__ == "__main__":
    solve()