import sys

def Input_Data():
	readl = sys.stdin.readline
	N = int(readl()) # 택배 수거 지점 수 Number of parcels collection points
	base = [list(map(int,readl().split())) for _ in range(2)] # 택배 영업소 위치 입력 Parcels office location
	pos = [list(map(int,readl().split())) for _ in range(N)] # 택배 수거지점 위치 입력 Parcels collection point location
	return N, base, pos

ans = -1
# 입력 받는 부분 Input
N, base, pos = Input_Data()

# 여기서 부터 작성 Write the code
def get_cost(p1, p2, box_cnt):
	return (abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])) * (1 + box_cnt)

ans = float('inf')
all_visited = (1 << N) - 1

def dfs_b(visited, cur_pos, box_cnt, cost):
	global ans

	if cost >= ans:
		return

	if visited == all_visited:
		ans = min(ans, cost + get_cost(cur_pos, base[1], box_cnt))
		return

	for i in range(N):
		if visited & (1 << i):
			continue

		next_cost = cost + get_cost(cur_pos, pos[i], box_cnt)
		dfs_b(visited | (1 << i), pos[i], box_cnt + 1, next_cost)

def dfs_a(visited, cur_pos, box_cnt, cost):
	if cost >= ans:
		return

	# A 차량의 경로를 여기서 끝내고, 남은 지점은 B 차량이 방문합니다.
	cost_with_return = cost + get_cost(cur_pos, base[0], box_cnt)
	dfs_b(visited, base[1], 0, cost_with_return)

	for i in range(N):
		if visited & (1 << i):
			continue

		next_cost = cost + get_cost(cur_pos, pos[i], box_cnt)
		dfs_a(visited | (1 << i), pos[i], box_cnt + 1, next_cost)

dfs_a(0, base[0], 0, 0)
		
# 출력 하는 부분 Output
print(ans) 