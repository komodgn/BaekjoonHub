import sys
input = sys.stdin.readline

input()

A = [int(i) for i in input().split()]
B = [int(i) for i in input().split()]

for i in sorted(A + B):
    print(i, end=" ")
    