import sys


def check_cyrillic(text):
    for ch in text:
        if 'а' <= ch <= 'я' or 'А' <= ch <= 'Я':
            raise Exception("The script does not support your language yet.")


def shift_char(ch, shift, mode):
    if 'a' <= ch <= 'z':
        base = ord('a')
    elif 'A' <= ch <= 'Z':
        base = ord('A')
    else:
        return ch

    offset = ord(ch) - base

    if mode == 'encode':
        new_offset = (offset + shift) % 26
    else:
        new_offset = (offset - shift) % 26

    return chr(base + new_offset)


def caesar(text, shift, mode):
    check_cyrillic(text)
    result = []

    for ch in text:
        result.append(shift_char(ch, shift, mode))

    return ''.join(result)


def main():
    if len(sys.argv) != 4:
        raise Exception("Wrong arguments")

    mode = sys.argv[1]
    text = sys.argv[2]
    shift = int(sys.argv[3])

    if mode not in ('encode', 'decode'):
        raise Exception("Wrong arguments")

    print(caesar(text, shift, mode))


if __name__ == '__main__':
    main()
