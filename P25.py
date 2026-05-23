import pandas as pd

def analyze_grocery_data(file_path):
    # 讀取 CSV 資料
    df = pd.read_csv(file_path)

    # 步驟 0：清洗單價資料，去除 '$' 與多餘空白，並轉換為浮點數
    df['Unit_Price_Clean'] = df['Unit_Price'].replace(r'[\$,]', '', regex=True).astype(float)

    # (1) 計算每個商品的總庫存價值
    df['Total_Inventory_Value'] = df['Stock_Quantity'] * df['Unit_Price_Clean']

    # (2) 找出最暢銷的商品
    # 定位出 Sales_Volume 最大的索引值
    best_seller_idx = df['Sales_Volume'].idxmax()
    best_seller = df.loc[best_seller_idx]

    # (3) 計算9折後的收入
    df['Discounted_Revenue'] = df['Sales_Volume'] * df['Unit_Price_Clean'] * 0.9
    total_revenue = df['Discounted_Revenue'].sum()

    return df, best_seller, total_revenue


if __name__ == "__main__":
    file_name = 'Grocery_Inventory_and_Sales_Dataset.csv'

    # 執行運算
    processed_df, best_product, total_rev = analyze_grocery_data(file_name)

    # 輸出結果
    print("=== (1) 前五筆商品的總庫存價值與9折後收入預覽 ===")
    print(processed_df[['Product_Name', 'Total_Inventory_Value', 'Discounted_Revenue']].head())
    print("\n=================================================")

    print(f"=== (2) 最暢銷商品 ===")
    print(f"商品名稱: {best_product['Product_Name']}")
    print(f"銷售數量: {best_product['Sales_Volume']}")
    print(f"商品分類: {best_product['Catagory']}")
    print("======================\n")

    print(f"=== (3) 9折後收入總計 ===")
    print(f"所有商品9折後預估總計: ${total_rev:,.2f}")

    # 若有需要，可以將包含計算結果的新資料表輸出成 CSV
    # processed_df.to_csv('Processed_Grocery_Data.csv', index=False)