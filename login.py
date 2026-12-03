#!/usr/bin/python3

# imports
from getpass import getpass

# DB
# roles - admin, moderator, user
DB_ACCOUNTS = {
    1: {
        "name": "bob",
        "password": "bob",
        "role": "admin"
    },
    2: {
        "name": "alise",
        "password": "alise",
        "role": "user"
    },
    3: {
        "name": "janka",
        "password": "janka",
        "role": "moderator"
    }
}

isLogged = False
attempts = 3
# IEVADE



# LOGIKA 

# Parbaudam login un password ar DB vertibam
# Parbaudam lietotaja role / lomu
# role = admin - Izvadam You are admin
# role = moderator - Izvadam you are moderator
while attempts > 0 and isLogged == False:
    attempts -= 1

    login = input("Lietotajvards: ")
    # noslept paroli - getpass, savu funkc, kas aizvieto simobolus uz *
    password = getpass("Parole: ")

    for id in DB_ACCOUNTS:
        if login == DB_ACCOUNTS[id]["name"] and password == DB_ACCOUNTS[id]["password"]:
            isLogged = True
            break

if isLogged == True:
    print(f"Hello, {login}")
else:
    print("Invalid credentials")