# 5. 비밀번호 길이 검사

# 비밀번호가 8글자 이상이면 `True`, 아니면 `False`를 반환하는 `is_password_valid` 함수를 완성하시오.

def is_password_valid(user_data):
    # 여기에 코드를 작성하세요.
    if len(user_data['password']) >= 8:
        return True
    else:
        return False


#####################################################
user1 = {
    'id':'kim',
    'password':'12345678'
}
print(is_password_valid(user1)) # True

user2 = {
    'id':'lee',
    'password':'1234'
}
print(is_password_valid(user2)) # False
#####################################################