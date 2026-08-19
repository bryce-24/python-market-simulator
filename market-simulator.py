import numpy as np
import pandas as pd
import matplotlib as plt
import datetime
import random
from enum import Enum

ct = datetime.datetime.now()

class Side(Enum):
    SELL = 1
    BUY = 2

random_side = random.choice(list(Side))

class Trade:
    def __init__(self, id):
        self.id = id
        self.timestamp = ct
        self.price = random.randint(97, 103)
        self.quantity = random.randint(1, 25)
        random_side = random.choice(list(Side))
        self.side = random_side
    def print_trade_info(self):
        print(f"id: {self.id} \ntime: {self.timestamp} \nprice: {self.price} \nquantity: {self.quantity} \nside: {self.side}\n")

trades = []

for i in range(10000):
    new_trade = Trade(i + 1)
    trades.append(new_trade)

def menu():
    choice = 0
    while (choice != 8):
        printMenu()
        choice = input()
        match choice:
            case "1":
                average_trade_price()
            case "2":
                highest_price()
            case "3":
                lowest_price()
            case "4":
                total_volume()
            case "5":
                average_trade_size()
            case "6":
                number_of_buys()
            case "7":
                number_of_sells()
            case "8":
                return

def printMenu():
    print("What would you like to see?\n1. Average trade price\n2. Highest price\n3. Lowest price\n4. Total volume\n5. Average trade size\n6. Number of buys\n7. Number of sells\n8. Exit")

def average_trade_price():
    total_price = 0
    for trade in trades:
        total_price += trade.price
    print(f"The average trade price is {total_price / len(trades)}.\n")


def highest_price():
    print(f"The highest price is {max(trade.price for trade in trades)}.\n")


def lowest_price():
    print(f"The lowest price is {min(trade.price for trade in trades)}.\n")


def total_volume():
    total_quantity = 0
    for trade in trades:
        total_quantity += trade.quantity
    print(f"The total volume is {total_quantity}.\n")


def average_trade_size():
    total_quantity = 0
    for trade in trades:
        total_quantity += trade.quantity
    print(f"The average trade size is {total_quantity / len(trades)}.\n")


def number_of_buys():
    total_buys = 0
    for trade in trades:
        if trade.side.name == "BUY":
            total_buys += 1
    print(f"There are {total_buys} total buys.\n")

def number_of_sells():
    total_sells = 0
    for trade in trades:
        if trade.side.name == "SELL":
            total_sells += 1
    print(f"There are {total_sells} total sells.\n")

menu()
