import pandas as pd
import numpy as np

print("Initiating raw data purge...")

try:
    # Loading data
    df = pd.read_csv("wfp_food_prices_ken.csv")

    # Filter strictly for maize
    maize_commodities = [
        'Maize', 'Maize (white)', 'Maize flour',
        'Maize (white, dry)', 'Maize flour (white)'
    ]
    df_maize = df[df['commodity'].isin(maize_commodities)].copy()

    # Handle nulls
    df_maize['admin1'] = df_maize['admin1'].fillna('UnknownRegion')
    df_maize['admin2'] = df_maize['admin2'].fillna('UnknownSubRegion')

    # Drop columns that provide zero value
    columns_to_drop = ['currency', 'priceflag', 'commodity_id', 'market_id', 'latitude', 'longitude']
    df_maize = df_maize.drop(columns=columns_to_drop)

   # renaming columns
    df_maize.rename(columns={
        'date': 'TransactionDate',
        'admin1': 'Region',
        'admin2': 'SubRegion',
        'market': 'MarketName',
        'category': 'Category',
        'commodity': 'CommodityType',
        'unit': 'UnitSize',
        'pricetype': 'SaleType',
        'price': 'PriceKes',
        'usdprice': 'PriceUsd'
    }, inplace=True)

    # Standardize units
    def normalize_price(row):
        if row['UnitSize'] == '90 KG':
            return row['PriceKes'] / 90.0
        elif row['UnitSize'] == '50 KG':
            return row['PriceKes'] / 50.0
        return row['PriceKes']

    df_maize['PriceNormalized'] = df_maize.apply(normalize_price, axis=1)

    # Save the cleaned dataset
    output_file = "CleanedMaizePrices.csv"
    df_maize.to_csv(output_file, index=False)

    print(f"Purge complete. {len(df_maize)} rows saved to {output_file}. Ready for the Microsoft web portal.")

except FileNotFoundError:
    print("Error: The raw UN dataset is missing. Are you in the right directory?")
