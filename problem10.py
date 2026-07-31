# 6. 아이디 첫 글자 검사

# 아이디의 첫 글자가 영문자이면 `True`, 아니면 `False`를 반환하는 `is_first_alpha` 함수를 완성하시오.

def is_first_alpha(user_data):
    id = user_data['id']
    first_id = id[0]
    if first_id.isalpha():
        return True
    else:
        return False
    # 여기에 코드를 작성하세요.
    


#####################################################
user1 = {'id':'kim123'}
print(is_first_alpha(user1)) # True

user2 = {'id':'1kim'}
print(is_first_alpha(user2)) # False
#####################################################