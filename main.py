from products import Book, MusicAlbum, SoftwareLicense
from cart import ShoppingCart
from recommendation import compute_follow_patterns



book1 = Book(id="A", title="Python 101", author="John Doe", pages=200, price_eur=25.0, weight=0.5)
album1 = MusicAlbum(id="B", artist="Artist X", title="Hits", tracks=10, price_eur=12.0, weight=0.1)
album2 = MusicAlbum(id="C", artist="Artist Y", title="Live", tracks=8, price_eur=15.0, weight=0.15)
sw1 = SoftwareLicense(id="D", license_name="Windows Pro", price_eur=199.0)

cart = ShoppingCart()
cart.add(book1)
cart.add(album1)
cart.add(sw1)

print("Total price:", cart.total_price())
print("Total weight:", cart.total_weight())


carts = [
    [book1, album1],
    [book1, album1],
    [book1, album2],
    [album2, album1],
]

patterns = compute_follow_patterns(carts)
print(patterns)
