import sys


def write_letter(email):
    with open('employees.tsv', 'r', encoding='utf-8') as f:
        next(f)  # пропускаем заголовок

        for line in f:
            name, surname, stored_email = line.strip().split('\t')
            if stored_email == email:
                print(
                    f"Dear {name}, welcome to our team! "
                    "We are sure that it will be a pleasure to work with you. "
                    "That’s a precondition for the professionals that our company hires."
                )
                return

    raise Exception("Email not found")


def main():
    if len(sys.argv) != 2:
        raise Exception("Wrong arguments")

    write_letter(sys.argv[1])


if __name__ == '__main__':
    main()
