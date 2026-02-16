class Book:
    def __init__(self,title,author,ISBN,available): #init cal by itself
        self.title=title
        self.author=author
        self.ISBN=ISBN
        self.available=available
c1=Book("wing of fire","APJ","123","12345 ")
print(c1.title)
print(c1.author)
print(c1.ISBN)
print(c1.available)
library=[]
def add_book():
    book=input("enter book name to be added:")
    library.append(book) 
    print(f"{book} has been added")
def issue_book():
    book=input("enter book name to be issued:")
    if book in library:
        library.remove(book)
        print(f"{book} has been issued")
    else:
        print("book not found")
def return_book():
    book=input("enter book name to be returned:")
    library.append(book)
    print(f"{book} has been returned")
def display_book():
    if not library:
        print ("no books are present in the library")
    else:
        print("list of books")
        id=1
        for book in library:
            print(f"{id},{bbok}")
            id+=1
        print()
while(True):
    print("library system")
    print("add book")
    print("issue book")
    print("return book")
    print("display book")

    choice=int(input("enter your choice:"))
    if choice==1:
        add_book()
    elif choice==2:
        issue_book()
    elif choice==3:
        return_book()
    elif choice==4:
        display_view()
    elif choice==5:
        print("exit","thank you")
        break
    
               
    
  

    


