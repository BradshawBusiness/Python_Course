# format specifiers = {value:flages} format value based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number) = allocate that many spaces
# :03 = allocate and zero pad that many spaces
# :< = left justify
# :> right justify
# :^ center allign
# :+ = use a plus sign to indicate psoitive value
# := = place sign to leftmost position
# :  = inster a space before positive numbers
# :, = comma separator



price1 = 3000.14159
price2 = -987928.67
price3 = 12.343256

print(f"Price 1 is ${price1:,}")
print(f"Price 2 is ${price2:,}")
print(f"Price 3 is ${price3:+,.2f}")