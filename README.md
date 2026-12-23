ERB Certificate in Python Web Framework Development Assistant Home work
Course code CT209DS 
course number : 011
Student name : Lee KM
Student no. : 016

# Program setup

first open python postgres to create database "homework01a"

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver 8000 
```
# Description

USe Web browser to open homepage. 
The program setup three sample django data models :

- Restaurant
- Booking
- Supplier 

On hompage can import 3 sample data files in csv format :

- sample_restaurants.csv
- sample_bookings.csv
- sample_suppliers.csv

After import on homepage can export or delete data

Login to /Admin can check database data

