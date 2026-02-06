try:
    num = int("xyz")   
    result = 10 / 0    
except ValueError:
    print("Error: Invalid conversion!")
except ZeroDivisionError:
    print("Error: Division by zero!")
except Exception as e:
    print("Other error:", e)