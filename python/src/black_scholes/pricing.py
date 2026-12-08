import math

from python.src.black_scholes.distributions import normal_cdf

def calculate_d1_d2(S, K, T, r, sigma):

    d1 = (
        math.log(S / K)
        + (r + 0.5 * sigma**2) * T
    ) / (sigma * math.sqrt(T))

    d2 = d1 - sigma * math.sqrt(T)

    return d1, d2

def call_price(S, K, T, r, sigma):

    d1, d2 = calculate_d1_d2(S, K, T, r, sigma)

    price = (
        S * normal_cdf(d1)
        - K * math.exp(-r * T) * normal_cdf(d2)
    )

    return price

def put_price(S, K, T, r, sigma):

    d1, d2 = calculate_d1_d2(S, K, T, r, sigma)

    price = (
        K * math.exp(-r * T) * normal_cdf(-d2)
        - S * normal_cdf(-d1)
    )

    return price