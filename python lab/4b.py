try:
    f = open('example.txt', 'r')
    content = f.read()
    print(content)
except FileNotFoundError:
    print("File not found!")
finally:
    try:
        f.close()
        print("File closed.")
    except:
        pass
