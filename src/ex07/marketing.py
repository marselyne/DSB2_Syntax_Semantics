import sys


def get_clients():
    return set([
        'andrew@gmail.com', 'jessica@gmail.com', 'ted@mosby.com',
        'john@snow.is', 'bill_gates@live.com', 'mark@facebook.com',
        'elon@paypal.com', 'jessica@gmail.com'
    ])


def get_participants():
    return set([
        'walter@heisenberg.com', 'vasily@mail.ru',
        'pinkman@yo.org', 'jessica@gmail.com', 'elon@paypal.com',
        'pinkman@yo.org', 'mr@robot.gov', 'eleven@yahoo.com'
    ])


def get_recipients():
    return set([
        'andrew@gmail.com', 'jessica@gmail.com', 'john@snow.is'
    ])


def call_center():
    return get_clients() - get_recipients()


def potential_clients():
    return get_participants() - get_clients()


def loyalty_program():
    return get_clients() - get_participants()


def main():
    if len(sys.argv) != 2:
        raise Exception("Wrong arguments")

    task = sys.argv[1]

    if task == 'call_center':
        result = call_center()
    elif task == 'potential_clients':
        result = potential_clients()
    elif task == 'loyalty_program':
        result = loyalty_program()
    else:
        raise Exception("Wrong task")

    for email in result:
        print(email)


if __name__ == '__main__':
    main()
