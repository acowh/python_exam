# # 10. 모든 점수 합계

# 리스트의 모든 점수의 합을 반환하는 `total_score` 함수를 완성하시오.

# **조건**

# - `sum()` 사용 금지


def total_score(scores):
    for score in scores:
        if score not in scores:
            score += score
    return score
        

    # 여기에 코드를 작성하세요.
    


#####################################################
print(total_score([10,20,30])) # 60
print(total_score([100])) # 100
#####################################################