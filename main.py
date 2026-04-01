# --- INDUSTRIAL ENGINEERING: INVENTORY & LEAD TIME TRACKER ---
# Created by: Ecrin (Industrial Engineering Student)
# Focus: Supply Chain Management & Process Optimization

def calculate_lead_time(order_date, delivery_date):
    #Calculates the time difference between order and delivery.
    return delivery_date - order_date

def check_stock_status(current_stock, reorder_point):
    #Checks if we need to reorder based on safety stock levels.
    if current_stock <= reorder_point:
        return "CRITICAL: Reorder Immediately!"
    return "STABLE: Stock level is sufficient."

def production_dashboard():
    print("=== Production & Inventory Decision Support System ===")
    
    while True:
        try:
            print("\n--- Input Production Data ---")
            item_name = input("Enter Product Name: ")
            current_stock = int(input(f"Current Stock for {item_name}: "))
            reorder_point = int(input(f"Safety Stock (Reorder Point) for {item_name}: "))
            
            # Poka-Yoke: Checking stock status
            status = check_stock_status(current_stock, reorder_point)
            print(f"\nAnalysis for {item_name}: {status}")
            
            # Calculating Lead Time (Efficiency Metric)
            print("\n--- Efficiency Metrics ---")
            order_day = int(input("Order Day (1-30): "))
            delivery_day = int(input("Delivery Day (1-30): "))
            
            lead_time = calculate_lead_time(order_day, delivery_day)
            print(f"Current Lead Time: {lead_time} days")
            
            if lead_time > 5:
                print("Warning: Supply chain is slow. Consider changing suppliers.")
            else:
                print("Efficiency: Lead time is within optimal range.")

        except ValueError:
            print("Error: Please enter numeric values for stock and days.")
            continue

        # Exit Strategy
        exit_choice = input("\nPerform another analysis? (yes/no): ").lower()
        if exit_choice != 'yes':
            print("System closing. Optimization complete!")
            break

if __name__ == "__main__":
    production_dashboard()
