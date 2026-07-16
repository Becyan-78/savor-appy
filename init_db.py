import sqlite3

connection = sqlite3.connect('savor.db')
cursor = connection.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS menu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price INTEGER NOT NULL,
    description TEXT NOT NULL
)
''')

sample_menu = [
    ('Artisan Matcha Latte', 'Coffee & Tea', 6, 'Ceremonial grade Japanese matcha whisked with creamy oat milk.'),
    ('Caramel Macchiato', 'Coffee & Tea', 5, 'Rich espresso with vanilla syrup and caramel drizzle.'),
    ('Truffle Smash Burger', 'Food & Mains', 18, 'Double smashed patties, aged cheddar, and garlic truffle aioli on a brioche bun.'),
    ('Spicy Vodka Rigatoni', 'Food & Mains', 22, 'House-made pasta tossed in a creamy, Calabrian chili tomato sauce.'),
    ('Smoked Old Fashioned', 'Bar & Cocktails', 15, 'Bourbon, bitters, and a touch of maple, infused with hickory smoke.'),
    ('Espresso Martini', 'Bar & Cocktails', 14, 'Freshly pulled espresso shaken with vodka and coffee liqueur.'),
    ('Warm Chocolate Lava Cake', 'Desserts', 10, 'Rich chocolate cake with a molten center, served with vanilla bean gelato.')
]

cursor.executemany('INSERT INTO menu (name, category, price, description) VALUES (?, ?, ?, ?)', sample_menu)
connection.commit()
connection.close()
print("Database 'savor.db' created successfully with delicious menu items!")