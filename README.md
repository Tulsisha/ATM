# Smart ATM Banking System (Learning Project)

A beginner-friendly ATM simulation built with Django, HTML, CSS and JavaScript.
It is a local educational demo only — not connected to any real bank or payment network.

## Requirements
- Python 3.10+
- Internet access once, to install Django

## Run on Windows (VS Code terminal)
1. Extract the ZIP.
2. Open the `Smart_ATM_Banking_System` folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

4. Install Django:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Create database tables:

   ```powershell
   python manage.py migrate
   ```

6. Create the demo account:

   ```powershell
   python manage.py seed_demo
   ```

7. Start the server:

   ```powershell
   python manage.py runserver
   ```

8. Open http://127.0.0.1:8000/ in your browser.

## Demo login
- Account number: `1002003001`
- ATM PIN: `1234`

The seed command resets this demo account's balance to ₹25,000 and clears its transactions.
Run it only when you want to reset the demo data.

## Features
- PIN login and logout
- Dashboard and balance display
- Deposit and withdrawal
- ₹500-multiple withdrawal validation
- Insufficient balance checks
- Change PIN
- Recent transaction history
- Responsive layout

## Notes
- The demo uses Django's password hashing for the PIN and Django CSRF protection.
- This is a learning simulation. Do not use real account details or real money.
- SQLite is suitable for this local demo. A production financial system needs professional security,
  auditing, fraud controls, stronger authentication, and a properly managed database.
