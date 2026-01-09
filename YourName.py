def solve():
    n = int(input()) #5
    for _ in range(n):
        l = int(input()) #7
        s, t = input().split() #humitsa mitsuha
        if sorted(s) == sorted(t):
            print("YES")
        else:
            print("NO")

if __name__ == "__main__":
    solve()



from collections import Counter
def solve():
    n = int(input()) #5
    for _ in range(n):
        l = int(input()) #7
        s, t = input().split() #humitsa mitsuha
        if Counter(s) == Counter(t):
            print("YES")
        else:
            print("NO")