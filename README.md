# NOVA CART — CodeAlpha Task 1

A full-stack e-commerce demo built with Django, HTML, CSS, JavaScript and SQLite.

## Features
- Responsive dark premium storefront with electric-lime accents
- Product catalogue, search and category filtering
- Product detail pages and related products
- Session-based shopping cart (add, update quantity, remove)
- User registration, login and logout
- Checkout form and order creation
- Stock validation and inventory reduction when an order is placed
- User order history
- Django admin to manage products and orders
- Demo checkout only: no real payment gateway is connected

## Requirements
- Python 3.10+
- pip

## Run on Windows (PowerShell)
Open PowerShell inside this project folder:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py seed_products
python manage.py createsuperuser
python manage.py runserver
```

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Open:
- Store: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- User id : harshith24
- Password : Harshith@2456

## Run on macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
python manage.py makemigrations store
python manage.py migrate
python manage.py seed_products
python manage.py createsuperuser
python manage.py runserver
```

## Add / edit products
1. Sign in to `/admin/` using your superuser.
2. Open Products and add a product.
3. Add an image URL (optional), price, stock and category.
4. Mark selected products as Featured to show a NOVA PICK label.

The seed command adds sample products only when the product table is empty. Sample images use remote Unsplash image URLs, so internet access is needed for those images. Replace them with your own licensed product images for a real deployment.

## Important before deployment
This is an internship/demo project. Before public deployment:
- Set `DEBUG = False` and use environment variables for `SECRET_KEY`.
- Configure `ALLOWED_HOSTS`, HTTPS, secure cookies and production static-file serving.
- Use PostgreSQL or another production database.
- Add a real payment provider only after configuring its server-side verification and webhook flow.
- Add shipping, tax, privacy policy, terms and customer support details.
