#########2. 평균 이상인 점수 개수 #######
#전체 점수의 평균 이상인 점수의 개수를 반환하는 count_over_average 함수를 완성하시오.

def count_over_average(scores):
    # 여기에 코드를 작성하세요.
    average_scores = sum(scores) / len(scores)
    a = []
    for score in scores:
        if score >= average_scores:
            a.append(score)
    return len(a)


#####################################################
print(count_over_average([50, 60, 70, 80])) # 2
print(count_over_average([100, 100, 100])) # 3
#####################################################