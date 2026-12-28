
import pandas as pd
import numpy as np


def calculate_statistics(df):

    total_revenue = df["total_revenue"].sum()

    order_revenue = df.groupby(
        "order_id"
    )["total_revenue"].sum()

    average_order_value = order_revenue.mean()


    highest_transaction = df["total_revenue"].max()

   
    lowest_transaction = df["total_revenue"].min()


    revenue_std = np.std(
        df["total_revenue"],
        ddof=1
    )

    average_quantity = df["quantity"].mean()

    print("\n========== BUSINESS STATISTICS ==========")

    print("Total Revenue:", round(total_revenue, 2))

    print("Average Order Value:",
          round(average_order_value, 2))

    print("Highest Transaction:",
          round(highest_transaction, 2))

    print("Lowest Transaction:",
          round(lowest_transaction, 2))

    print("Revenue Standard Deviation:",
          round(revenue_std, 2))

    print("Average Quantity:",
          round(average_quantity, 2))


def top_customers(df):

    customers = df.groupby(
        "customer_id"
    )["total_revenue"].sum()

    customers = customers.sort_values(
        ascending=False
    ).head(10)

    print("\n========== TOP 10 CUSTOMERS ==========")
    print(customers)

    return customers


def monthly_revenue(df):

    monthly = df.groupby(
        df["order_date"].dt.to_period("M")
    )["total_revenue"].sum()

    print("\n========== MONTHLY REVENUE ==========")
    print(monthly)

    # Calculate monthly growth percentage
    growth = monthly.pct_change() * 100

    print("\n========== MONTHLY GROWTH ==========")
    print(growth.round(2))

    return monthly



def category_analysis(df):

    category = df.groupby(
        "category"
    )["total_revenue"].sum().sort_values(
        ascending=False
    )

    print("\n========== CATEGORY REVENUE ==========")
    print(category)

    print("\nBest Performing Category:",
          category.idxmax())

    return category


def country_analysis(df):

    country = df.groupby(
        "country"
    )["total_revenue"].sum().sort_values(
        ascending=False
    )

    print("\n========== COUNTRY REVENUE ==========")
    print(country)

    return country



def product_analysis(df):

    products = df.groupby(
        "product"
    )["total_revenue"].sum().sort_values(
        ascending=False
    )

    print("\n========== TOP PRODUCTS ==========")
    print(products.head(10))

    return products
