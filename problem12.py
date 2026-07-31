# # 8. 리스트에서 가장 긴 문자열 찾기

# 가장 긴 문자열을 반환하는 `longest_word` 함수를 완성하시오.

# **조건**

# - `max()` 사용 금지

def longest_word(words):
    longest_list = ['']
    for word in words:
        if len(word) >= len(longest_list[0]):
            longest_list.insert(0,word)
    return longest_list[0]


    # 여기에 코드를 작성하세요.


#####################################################
print(longest_word(["hi","banana","apple"])) # banana
print(longest_word(["python","java"])) # python
#####################################################

