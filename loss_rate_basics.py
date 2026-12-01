forest_2000 = 78063555
loss = [86007, 80456, 73869, 101309, 162996]
forest = forest_2000
year = 2001

for l in loss:
    rate = (l / forest) * 100
    print(f"{year}: forest at start {forest} ha, lost {l} ha, loss rate {rate:.3f}%")
    forest = forest - l
    year = year + 1