def open_jupyter(filename):

    with open('D:/Neural_networks/Untitled.ipynb')as f:
        c = f.read()
    with open(filename, 'w') as file:
        b = file.write(c)
    return b


open_jupyter('D:/Neural_networks/Lesson_29/train_29.ipynb')


1