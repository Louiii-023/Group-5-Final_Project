import csv
from utils.exceptions import InventoryError

class FileHandler:
    @staticmethod
    def export_inventory(products, filename):
        """
        Exports the inventory list to a CSV file.
        Uses context managers (with open) and streams.
        Sorts products by stock level using a lambda function.
        """
        try:
            # Lambda Requirement: Sort products by stock (index 2 corresponds to stock in tuple)
            # Assuming product tuple is (id, name, stock, price)
            # We want to be safe, so we check if it's a dict or tuple.
            
            sorted_products = sorted(products, key=lambda p: p['stock'] if isinstance(p, dict) else p[2])
            
            with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = ['ID', 'Name', 'Stock', 'Price']
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

                writer.writeheader()
                for product in sorted_products:
                    # Handle both tuple and dict inputs to be safe
                    if isinstance(product, dict):
                         writer.writerow({
                            'ID': product.get('id'),
                            'Name': product.get('name'),
                            'Stock': product.get('stock'),
                            'Price': product.get('price')
                        })
                    else:
                        writer.writerow({
                            'ID': product[0],
                            'Name': product[1],
                            'Stock': product[2],
                            'Price': product[3]
                        })
                        
            return True
        except Exception as e:
            raise InventoryError(f"Failed to export inventory: {str(e)}")
