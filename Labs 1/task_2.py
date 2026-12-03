# TODO Найдите количество книг, которое можно разместить на дискете
discet = 1.44
book = 100
str_page = 50
simbol_str = 25
mass_simbol = 4

mass_book = book * str_page * simbol_str * mass_simbol

mass_book_in_kb = mass_book / 1024
discet_in_kb = 1.44 * 1024
books = discet_in_kb // mass_book_in_kb
print("Количество книг, помещающихся на дискету:", round(books))
