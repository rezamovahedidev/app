from utils import PasswordManager


def main():
    manager = PasswordManager()
    while True:
        try:
            service = input(
                'Enter the service\n 1-create the password\n 2-list of password\n 3-number\n 4-string\n 5-remove ')
            if service == '1':
                len_ = int(input('Enter the len of password:\n'))
                pwd = manager.g_random_password(lentgh=len_)
                print('gnerated the password\n')
                manager.save_password(password=pwd)

            elif service == '2':
                manager.show_password('password.txt')

            elif service == '3':
                manager.number_password(lenght=len_)
                len_ = int(input('Enter the len of password:\n'))
                pwd = manager.number_password(lentgh=len_)
                print('gnerated the password\n')

            elif service == '4':
                len_ = int(
                    input('Enter the len of password:\n'))
                pwd = manager.g_random_password(lentgh=len_)
                manager.string_password(lenght=len_)

            elif service == '5':
                pwd = manager.remove_password(pwd=pwd)

        except KeyboardInterrupt:
            print('program is stopped')
            break


if __name__ == '__main__':
    main()
