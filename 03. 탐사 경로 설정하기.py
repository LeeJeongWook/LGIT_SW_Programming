import sys
from collections import deque

def Input_Data():
	readl = sys.stdin.readline
	R, C = map(int,readl().split())
	map_city = [readl().strip() for _ in range(R)]
	return R, C, map_city


# 입력 받는 부분
R, C, map_city = Input_Data()

# 여기서부터 작성
INF = float('inf')
d = ((0,1),(0,-1),(-1,0),(1,0))

def BFS(ir, ic):
	dist = [[-1] * C for _ in range(R)]
	q = deque()
	q.append((ir, ic))
	dist[ir][ic] = 0
	while q:
		r, c = q.popleft()
		for dr, dc in d:
			nr, nc = r + dr, c + dc
			if 0 <= nr < R and 0 <= nc < C and map_city[nr][nc] != '*' and dist[nr][nc] == -1:
				dist[nr][nc] = dist[r][c] + 1
				q.append((nr, nc))
	return dist

dest_dict = {}
for i in range(R):
	for j in range(C):
		if map_city[i][j] == 'S':
			dest_dict[0] = (i,j)
		elif '1' <= map_city[i][j] <= '9':
			dest_dict[int(map_city[i][j])] = (i,j)
			
dest_list = [dest_dict[0]] + [dest_dict[i] for i in dest_dict]
n = len(dest_list)

dist_matrix = [[INF] * n for _ in range(n)]

for i in range(n):
	ir, ic = dest_list[i]
	tmp_dist = BFS(ir, ic)
	for j in range(n):
		tr, tc = dest_list[j]
		tdist = tmp_dist[tr][tc]
		if tdist != -1:
			dist_matrix[i][j] = tdist

dp = [[INF] * n for _ in range(1 << n)]
dp[1 << 0][0] = 0

for mask in range(1 << n):
	for i in range(n):
		if dp[mask][i] == INF:
			continue
		for j in range(n):
			if(mask & (1 << j)) == 0:
				nxt_mask = mask | (1 << j)
				new_cost = dp[mask][i] + dist_matrix[i][j]
				if new_cost < dp[nxt_mask][j]:
					dp[nxt_mask][j] = new_cost

full_mask = (1 << n) -1
sol= INF
for i in range(n):
	cost = dp[full_mask][i] + dist_matrix[i][0]
	if cost < sol:
		sol = cost
		
# 출력하는 부분
print(sol)