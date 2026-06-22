# errors_practice.py

# ---------------- KeyError ----------------
print("----- KeyError -----")

d = {"name": "Deepak", "age": 22}

try:
    print(d["city"])      # city key does not exist
except KeyError as e:
    print("KeyError:", e)


# ---------------- ZeroDivisionError ----------------
print("\n----- ZeroDivisionError -----")

a = 10
b = 0

try:
    print(a / b)
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)


# ---------------- IndexError ----------------
print("\n----- IndexError -----")

nums = [10, 20, 30]

try:
    print(nums[5])        # list has only indices 0,1,2
except IndexError as e:
    print("IndexError:", e)


# ---------------- NameError ----------------
print("\n----- NameError -----")

try:
    print(username)       # username variable is not defined
except NameError as e:
    print("NameError:", e)


# ---------------- Multiple Exceptions ----------------
print("\n----- Multiple Exceptions Example -----")

try:
    l = [1, 2, 3]
    print(l[10])
    print(10 / 0)
except IndexError:
    print("IndexError occurred")
except ZeroDivisionError:
    print("ZeroDivisionError occurred")


# ---------------- Generic Exception ----------------
print("\n----- Generic Exception -----")

try:
    x = 10 / 0
except Exception as e:
    print("Error Type:", type(e).__name__)
    print("Error Message:", e)


print("\nProgram executed successfully.")