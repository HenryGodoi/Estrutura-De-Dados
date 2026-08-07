
Agenda = []

class Contato:
    def __init__(self, nome, telefone, email):
        self.nome = nome
        self.telefone = telefone
        self.email = email

Luis = Contato('Luis com s', '9999-8888', 'luis@gmail.com')
Puntel = Contato('Fernando Puntel', '8888-9999', 'puntel@gmail.com')
Luiz = Contato('Luiz com z', '9988-8899', 'luiz@gmail.com')

Agenda.append(Luis)
Agenda.append(Puntel)
Agenda.append(Luiz)

for i in range(len(Agenda)):
    print('Nome:', Agenda[i].nome)
    print('Telefone:', Agenda[i].telefone)
    print('E-mail:', Agenda[i].email)
    print()
