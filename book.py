class Book:
    def get_info(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price
    
    def discount(self):
        percent = int(input("Enter discount percent:"))
        self.price = self.price - (self.price * percent/ 100)

    def show(self):
        print(self.title, self.author, self.price)

b1 = Book()
b2 = Book()
b3 = Book()

b1.get_info("python", "Guido van Rossum", 10000)
b2.get_info("Ramayan", "Balmiki", 700)
b3.get_info("C++", "Hari", 900)

b1.discount()
b2.discount()
b3.discount()

b1.show()
b2.show()
b3.show()
