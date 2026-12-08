import math 
from src.black_scholes.distributions import normal_pdf, normal_cdf

# Test values
test_values = [-2, -1, 0, 1, 2]

print("Testing Normal Distribution Functions\n")

for x in test_values:

    pdf = normal_pdf(x)
    cdf = normal_cdf(x)

    print(f"x = {x}")
    print(f"PDF = {pdf:.6f}")
    print(f"CDF = {cdf:.6f}")
    print("----------------------")