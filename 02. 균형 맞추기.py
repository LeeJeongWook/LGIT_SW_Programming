import sys

def InputData():
	readl = sys.stdin.readline
	N = int(readl())
	Box = [list(map(int, readl().split())) for r in range(N)]
	return N, Box


ans = -1
# 입력 함수
##N : 상자의 크기

N, Box = InputData()
# 여기서부터 작성
chk = []

for i in range(N):
	cnt = 0
	for j in range(N):
		cnt += Box[i][j]
	chk.append(cnt)

for j in range(N):
	cnt = 0
	for i in range(N):
		cnt += Box[i][j]
	chk.append(cnt)

ans = (max(chk) * N) - sum(chk[:N])
# 출력
print(ans)