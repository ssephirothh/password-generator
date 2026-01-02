import random
def pswd_generator():
    alf='1234567890abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!?'
    changing_length=True
    while changing_length:
        length = input(f'Input password length (needs to be more than 0 and less than {len(alf)}): ')
        if length.isdigit():
            length=int(length)
            if 0< length < len(alf):
                changing_length = False
            else:
                print(f'Dumbass, try again')
        else:
            print('Length must be an integer')
    print()
    print('Basic symbols:',alf)
    print()
    changing_status=True
    while changing_status:
        change_status=input('Want to change the symbols? (y/n): ')
        if change_status== 'n':
            list_alf=[i for i in alf]
            random.shuffle(list_alf)
            return ''.join(list_alf[:length + 1])
            changing_status=False
        if change_status == 'y':
            print()
            choosing=True
            while choosing:
                add_or_remove = input('Want to add or remove symbols? (add/remove): ')
                if add_or_remove== 'add':
                    new_simbols=input('Enter the symbols you want to add: ')
                    alf+=new_simbols
                    list_alf=[i for i in alf]
                    random.shuffle(list_alf)
                    return ''.join(list_alf[:length + 1])
                    changing_status=False
                    choosing=False
                if add_or_remove== 'remove':
                    list_alf=[i for i in alf]
                    removing=True
                    while removing:
                        removing_simbols = input('Enter the symbols you want to remove (in order): ')
                        if removing_simbols in alf:
                                for i in removing_simbols:
                                    list_alf.remove(i)
                                    removing=False
                                    random.shuffle(list_alf)
                                    return ''.join(list_alf[:length + 1])
                        else:
                            print('Symbols not in list')
                        changing_status=False
                        choosing=False
                else:
                    print('Invalid mode')
        else:
            print('Invalid mode')
print('Your password:', pswd_generator())
