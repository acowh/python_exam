# 4. 홀수만 합하기

# 리스트 안의 홀수들의 합을 반환하는 `sum_odd` 함수를 완성하시오.


def sum_odd(numbers):
    odd_list = []
    for number in numbers:
        if number % 2 == 1:
            odd_list.append(number)
    return sum(odd_list)
    # 여기에 코드를 작성하세요.


#####################################################
print(sum_odd([1,2,3,4,5])) # 9
print(sum_odd([2,4,6])) # 0
#####################################################