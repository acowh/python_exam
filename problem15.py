# 11. 이메일 형식 검사

# 사용자의 이메일에 `'@'`가 포함되어 있으면 `True`, 아니면 `False`를 반환하는 `is_email_valid` 함수를 완성하시오.


def is_email_valid(user_data):
    # 여기에 코드를 작성하세요.
    if "@" in user_data['email']:
        return True
    else:
        return False



#####################################################
user1 = {
    'email':'abc@test.com'
}
print(is_email_valid(user1)) # True

user2 = {
    'email':'abctest.com'
}
print(is_email_valid(user2)) # False
#####################################################