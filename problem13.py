# 9. 음수 개수 세기

# 리스트에서 음수의 개수를 반환하는 `count_negative` 함수를 완성하시오.

def count_negative(numbers):
    negative = []
    for number in numbers:
        if number < 0:
            negative.append(number)
    return len(negative)

    # 여기에 코드를 작성하세요.


#####################################################
print(count_negative([-1,2,-3,4,-5])) # 3
print(count_negative([1,2,3])) # 0
#####################################################