import sys


def extract_names(file_path):
    with open(file_path, 'r', encoding='utf-8') as src, \
         open('employees.tsv', 'w', encoding='utf-8') as dst:

        dst.write("Name\tSurname\tEmail\n")

        for line in src:
            email = line.strip()
            if not email:
                continue

            local_part = email.split('@')[0]
            name, surname = local_part.split('.')

            name = name.capitalize()
            surname = surname.capitalize()

            dst.write(f"{name}\t{surname}\t{email}\n")


def main():
    if len(sys.argv) != 2:
        raise Exception("Wrong arguments")

    extract_names(sys.argv[1])


if __name__ == '__main__':
    main()
