
documents = [
    {'type': 'passport', 'number': '2207 876234', 'name': 'Василий Гупкин'},
    {'type': 'invoice', 'number': '11-2', 'name': 'Геннадий Покемонов'},
    {'type': 'insurance', 'number': '10006', 'name': 'Аристарх Павлов'}
]

directories = {
    '1': ['2207 876234', '11-2'],
    '2': ['10006'],
    '3': []
}


def get_owner_by_number(doc_number: str) -> str:
    for doc in documents:
        if doc['number'] == doc_number:
            return doc['name']
    return "владелец не найден"


def get_shelf_by_number(doc_number: str) -> str:
    for shelf, docs in directories.items():
        if doc_number in docs:
            return shelf
    return "документ не найден"
