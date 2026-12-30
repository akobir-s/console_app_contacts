class Auth:

    def __init__(self):
        self.file_name = 'users.txt'

        open(self.file_name, 'a').close()

    def get_users(self):
        users = []
        with open(self.file_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    user = line.split(',') #{['akobir', 'parol'], , []}
                    users.append(user)

        return users


    def register(self):
        username = input('Enter ur username ')
        password = input('Enter ur password ')

        if username=='' or password=='':
            print('All fields are required')
            return

        for user in self.get_users():
            if user[0]==username:
                print('This username is alrady taken')
                return

        with open(self.file_name, 'a') as file:
            file.write(f'{username},{password}\n')

        print('You have been registered successfully!')


    def login(self):
            username = input('Enter ur username ')
            password = input('Enter ur password ')
    
            if username=='' or password=='':
                print('All fields are required')
                return

            for user in self.get_users():
                if user[0]==username and user[1]==password:
                    print(f'Welcome dear {username}')
                    return username
            
            return None

class Contact:

    def __init__(self, username):
        self.username = username
        self.file_name = 'contacts.txt'

        open(self.file_name, 'a').close()

    def add_contact(self):
        name = input('Enter name of contact u want to add ')
        phone = input('Enter phone of contact u want to add ')

        if len(phone)<9:
            print('Number should be more then 9')
            return

        with open(self.file_name, 'a') as file:
            file.write(f'{self.username},{name},{phone}\n')

        print('This contact has been added')


    def get_contacts(self):
        contacts = []

        with open(self.file_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    contact = line.split(',') #[akobir, 'Numon', '900998877']
                    if contact[0]==self.username:
                        contacts.append(contact)

            return contacts


    def show_my_contacts(self):
        if not self.get_contacts():
            print('You dont have any contacts yet')
            return
        
        count = 0
        for contact in self.get_contacts():
            count+=1
            print('---'*4)
            print(f'ID: {count}')
            print(f'Name: {contact[1]}')
            print(f'Phone:{contact[2]}')
            print('---'*4)

    def delete_my_contact(self):
        name = input('Enter name contact u want to delete ')
        contacts = []
        found = False
        with open(self.file_name, 'r') as file:
            for line in file:
                if line.strip():
                    contact = line.split(',')
                    if name==contact[1] and contact[0]==self.username:
                        found = True
                        print('Contact has been deleted')
                    else:
                        contacts.append(contact)

        if not found:
            print(f'Not found any contact with this name {name}')
        else:
            with open(self.file_name, 'w') as file:
                for contact in contacts:
                    file.write(f'{contact[0]},{contact[1]},{contact[2]}\n')

    








auth = Auth()

while True:
    print('1.Register')
    print('2.Login')
    print('0.Exit')

    action = input('Enter ur action ')
    match action:
        case '1':
            auth.register()
        case '2':
            user = auth.login()
            if not user:
                print('Username or password are incorrect')
                continue
            else:
                contact = Contact(user)
                while True:
                    print('1.Add contact')
                    print('2.Show my contacts')
                    print('3.Delete my contacts')
                    print('0.Logout')

                    action = input('Enter ur action ')
                    match action:
                        case '1':
                            contact.add_contact()
                        case '2':
                            contact.show_my_contacts()
                        case '3':
                            contact.delete_my_contact()
                        case '0': 
                                break
                        case _:
                            print('Invalid action')
        case '0':
            print('Bye')
            break
        case _:
            print('Invalid action ')            



