class Library:
    def __init__(self,book_name,author_name,publication_year,number_copies):
        self.book_name=book_name
        self.author_name=author_name
        self.publication_year=publication_year
        self.number_copies=number_copies
    def archive(self):
        i=print("How many number of books that ypu want to archive:")
        for i in range(i):
            book_name=input("enter the name of the book:")
            author_name=input("enter the author name:")
            publication_year=int(input("enter the publication year:"))
            number_copies=int(input("enter the number of copies:"))
            print("Book Archived Successfully")
b1=Library(input("enter the name of the book:"),
           input("enter the author name:"),
           int(input("enter the publication year:")),
           int(input("enter the number of copies:")))