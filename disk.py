#균 초기 밀도 정하기
init_B_d = float(input("균의 초기 밀도를 알려주세요.(0<x<1)"))
while(True): #입력값이 범위 조건을 충족할 때까지 반복
    if init_B_d <= 0 or init_B_d >= 1:
        init_B_d = float(input("초기 밀도 범위가 잘못되었어요! 다시 입력해 주세요(0<x<1)"))
    else:
        break

#시료 초기 농도 정하기
init_AB_d = float(input("시료의 초기 농도를 알려주세요.(0<x<=1)"))
while(True): #입력값이 범위 조건을 충족할 때까지 반복
    if init_AB_d <= 0 or init_AB_d > 1:
        init_AB_d = float(input("초기 농도 범위가 잘못되었어요! 다시 입력해 주세요(0<x<=1)"))
    else:
        break

MIC = 0.005 # 최소 억제 농도(항생 물질이 균의 증식을 막을 수 있는 최저 농도) 설정

#확산 속도 설정하기
diff_rate = 0.1

#배양 온도 입력받기
temp = float(input("배양 온도를 설정해 주세요. 37도 전후가 이상적 배양 온도"))

#증식률 판단하기
r = 0
if abs(37-temp) <= 1:
    r = 0.6
elif abs(37-temp) <= 2:
    r = 0.5
elif abs(37 - temp) <= 3:
    r = 0.4
elif abs(37-temp) <= 4:
    r = 0.3
elif abs(37-temp) <= 5:
    r = 0.2
elif abs(37-temp) <= 6:
    r = 0.1
elif abs(37-temp) <= 7:
    r = 0.05



init_B_disk = [
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d],
        [init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d, init_B_d]
       ]

init_AB_disk = [
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, init_AB_d, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
       ]

#초기 B, 초기 AB를 A, B에 독립복사(얕은 복사 버그 방지)
B = []
AB = []
for row in range(21):
    new_line = []
    for col in range(21):
        new_line.append(init_B_disk[row][col])
    B.append(new_line)

for row in range(21):
    new_line = []
    for col in range(21):
        new_line.append(init_AB_disk[row][col])
    AB.append(new_line)


for i in range(20): #20 세대 반복
    next_B = []
    next_AB = []   
    #B, AB => next_B, next_AB(독립복사)
    for row in range(21): #B 복사
        new_line = []
        for col in range(21):
            new_line.append(B[row][col])
        next_B.append(new_line)
    for row in range(21): #AB 복사
        new_line = []
        for col in range(21):
            new_line.append(AB[row][col])
        next_AB.append(new_line)

    #AB 확산
    for row in range(21):
        for col in range(21):
            current_cell = AB[row][col]
            diff_amount = current_cell * diff_rate
            if current_cell > 0: #현재 좌표에 항생물질이 존재할 때
                if row - 1 >= 0: # (위가 존재한다면) 좌표의 위로 확산
                        next_AB[row - 1][col] += diff_amount
                        next_AB[row][col] -= diff_amount
                if row + 1 <= 20: # (아래가 존재한다면) 좌표의 아래로 확산
                        next_AB[row + 1][col] += diff_amount
                        next_AB[row][col] -= diff_amount
                if col - 1 >= 0: # (왼쪽이 존재한다면) 좌표의 왼쪽으로 확산
                        next_AB[row][col - 1] += diff_amount
                        next_AB[row][col] -= diff_amount
                if col + 1 <= 20: # (오른쪽이 존재한다면) 좌표의 오른쪽으로 확산
                        next_AB[row][col + 1] += diff_amount
                        next_AB[row][col] -= diff_amount

    # B 번식, 억제(과학적으로는 정균)
    for row in range(21):
        for col in range(21):
            if AB[row][col] >= MIC:
                next_B[row][col] = B[row][col]
            else:
                next_B[row][col] = min(1.0, B[row][col] + (r * B[row][col] * (1 - B[row][col])))

    B = next_B
    AB = next_AB

    #출력. 범위를 나누어 균의 많고 적음을 표현
    print("=== 제", i + 1, "세대 ===")
    for row in range(21):
        for col in range(21):
            val = B[row][col]
            if val < 0.2:
                print(".", end=" ")
            elif val < 0.4:
                print(":", end=" ")
            elif val < 0.6:
                print("+", end=" ")
            elif val < 0.8:
                print("*", end=" ")
            else:
                print("#", end=" ")
        print()  # 21칸을 다 찍은 뒤 줄바꿈
    input("엔터를 눌러 다음 세대로")
