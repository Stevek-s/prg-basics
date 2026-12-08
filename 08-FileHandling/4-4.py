with open('08-FileHandling/it_company.csv', 'r') as file:
        while True:
            count = 1
            for i in file:
                count += 1
                print(i, end='')
                if count == 6: break
            input("Press enter key: ")


