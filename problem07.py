# 3. 짝수 개수 구하기

# 리스트 안의 짝수의 개수를 반환하는 `count_even` 함수를 완성하시오.

def count_even(numbers):
    # 여기에 코드를 작성하세요.
    even_list = []
    for number in numbers:
        if number % 2 == 0:
            even_list.append(number)
    return len(even_list)


#####################################################
print(count_even([1,2,3,4,5])) # 2
print(count_even([2,4,6,8])) # 4
#####################################################