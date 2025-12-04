import gspread
def get_sheet():
    client = gspread.service_account(filename="service_account.json")
    return client.open("InventorySheet").sheet1

def add_product_to_sheet(product):

    sheet = get_sheet()
    sheet.append_row([
        product.name,     
        product.barcode,  
        str(product.price),   
        product.stock     
    ])

def update_stock_in_sheet(barcode_value, new_stock):
    sheet = get_sheet()
    rows = sheet.get_all_records()  # dicts using header row

    for i, row in enumerate(rows, start=2):  
        # Use exact header name from your sheet
        if "barcode" in row and row["barcode"] == barcode_value:
            
            sheet.update_cell(i, 4, new_stock)
            break
