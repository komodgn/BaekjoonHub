import sys
input = sys.stdin.readline

n, game_type = input().split() 
names = [input() for _ in range(int(n))]
games = {"Y":1, "F": 2, "O": 3}

people_count = len(set(names))

print(people_count // games[game_type])
