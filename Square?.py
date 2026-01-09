def solve():
    n = int(input())
    for _ in range(n):
        # 1 2 3 4
        #<"1","2","3","4">
        #<1,2,3,4>
        #[1,2,3,4]
        arr = list(map(int, input().split()))
        if arr.count(arr[0]) == 4:
            print("YES")
        else:
            print("NO")
if __name__ == "__main__":
    solve()