def convert_csv_to_tsv():
    with open('ds.csv', 'r', encoding='utf-8') as src, open('ds.tsv', 'w', encoding='utf-8') as dst:
        for line in src:
            result = []
            in_quotes = False

            for char in line:
                if char == '"':
                    in_quotes = not in_quotes
                    result.append(char)
                elif char == ',' and not in_quotes:
                    result.append('\t')
                else:
                    result.append(char)

            dst.write(''.join(result))


if __name__ == '__main__':
    convert_csv_to_tsv()
