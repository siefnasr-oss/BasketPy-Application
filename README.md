# 🧺 BasketPy

A command-line grocery store simulator built with pure Python — no external libraries. BasketPy lets users log in (or create an account), browse a product catalog, build a shopping cart, and check out with a final itemized bill.

Built as a learning project to practice core Python fundamentals: dictionaries, nested loops, conditionals, and control flow.

## Features

- 🔐 **Login system** — sign in with an existing username/password, or create a new account on the fly
- 🛒 **Product catalog** — browse available products with live price and quantity info
- 📦 **Shopping cart** — add multiple products, with quantity validation against available stock
- 🧾 **Checkout receipt** — itemized order summary with a final total price
- 🔁 **Input validation** — handles wrong passwords, invalid products, out-of-stock quantities, and invalid menu choices gracefully

## How It Works

1. Run the app and enter a username.
2. If the username exists, enter your password to log in. If not, you'll be offered the chance to create a new account.
3. Once logged in, the full product list is displayed with prices and available quantities.
4. Choose whether to place an order — pick a product and a quantity (validated against stock).
5. Keep adding products to your cart, or finish up.
6. On checkout, get a full receipt with the total cost.

## Tech / Concepts Used

- Dictionaries & nested dictionaries.
- while loops (including while...else).
- for loops.
- if / elif / else conditional logic.
- Membership operators (in)
- String methods (.strip(), .title(), .capitalize(), .lower(), .center(), .items(), .....)

- 
## Sample Accounts (for testing)

| Username | Password    |
|----------|-------------|
| Ahmed    | ahmed@123   |
| Mohamed  | mo121314    |
| Aya      | aya000@1    |

*(Full list of test accounts is in the `MembersInfo` dictionary in the code.)*

## Author

Built by Sief Nasr.

## License

This project is open source and available under the [MIT License](LICENSE).
