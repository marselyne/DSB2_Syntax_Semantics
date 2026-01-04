def data_types():
    a = 1
    b = "hello"
    c = 2.5
    d = True
    e = [1, 2, 3]
    f = {"key": "value"}
    g = (1, 2)
    h = {1, 2}

    result = [type(a), type(b), type(c), type(d), type(e), type(f), type(g), type(h)]
    print(result)


if __name__ == '__main__':
    data_types()
