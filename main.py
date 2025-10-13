true_login = "sky@gmail.com"

true_password = "12345"

user_login = 12345
user_password =  "sky@gmail.com"

while user_login != true_login or user_password != true_password:
    if user_login == true_login and user_password == true_password:
        print("Вы вошли в систему")
    else:
        print("Логин и пароль неверный")
        break