# /// script
# [tool.marimo.runtime]
# auto_instantiate = false
# ///

import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    return np, pd


@app.cell
def _(pd):
    # save filepath to variable for easier access
    orders_file_path = "C:/Users/klein/Documents/Olist_E_ Com/data/processed/orders_ml.csv"

    # read the data and store data in DataFrame
    orders_data = pd.read_csv(orders_file_path)

    # print a summary of the data in orders data
    orders_data.describe()
    return (orders_data,)


@app.cell
def _(orders_data):
    # Missing value count
    missing_value_count = orders_data.isnull().sum()

    # Display des missing point
    missing_value_count[:]
    return (missing_value_count,)


@app.cell
def _(missing_value_count, np, orders_data):
    # how many total missing values do we have?
    total_cells = np.prod(orders_data.shape)
    missing_sum = missing_value_count.sum()

    # percent of data that is missing
    percent_missing = (missing_sum/total_cells) * 100
    print(percent_missing)
    return


@app.cell
def _(orders_data):
    # remove all the rows that contain a missing value
    orders_data.dropna(inplace=True)
    return


@app.cell
def _(orders_data, pd):
    # create a new column, date_parsed, with the parsed dates
    orders_data["order_purchase_copy"] = pd.to_datetime(orders_data["order_purchase_timestamp"], dayfirst=False, format='ISO8601')
    return


@app.cell
def _(orders_data):
    import os

    # Sauvegarde
    output_path = 'data/processed/orders_clean.csv'
    
    # Création du dossier si inexistant
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    orders_data.to_csv(output_path, index=False)
    print(f"Fichier sauvegardé sous : {output_path}")
    return


if __name__ == "__main__":
    app.run()
