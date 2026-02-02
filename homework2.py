try:
    gross = float(input("gross: "))
    children = int(input("children: "))
except:
    print("invalid input")
    quit()

# tax rate by gross
if gross < 1000:
    tax = 0.10
elif gross < 2000:
    tax = 0.12
elif gross < 4000:
    tax = 0.14
else:
    tax = 0.18

# child tax cut
if gross < 2000:
    tax = tax - children * 0.01
else:
    tax = tax - children * 0.005

if tax < 0:
    tax = 0

net = gross * (1 - tax)
print("net:", net)
