documents = [
    {'type': 'passport',  'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice',   'number': '11-2',        'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006',       'name': 'Аристарх Павлов'}
]

directories = {
    '1': ['2207 876234', '11-2'],
    '2': ['10006'],
    '3': []
}

def find_document_owner(doc_number):
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return None


def command_p():
    doc_number = input("Введите номер документа:\n")
    owner = find_document_owner(doc_number)
    if owner is not None:
        print(f"Владелец документа: {owner}")
    else:
        print("Документ с таким номером не найден.")


def main():
    while True:
        command = input("Введите команду (p - владелец документа, q - выход):\n").strip()

        if command == 'p':
            command_p()
        elif command == 'q':
            print("Работа программы завершена.")
            break
        else:
            print("Неизвестная команда. Доступные команды: p, q")

if __name__ == "__main__":
    main()
