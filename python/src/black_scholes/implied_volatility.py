import math
from .greeks import calculate_greeks
from python.src.black_scholes.pricing import call_price
from python.src.black_scholes.pricing import put_price


def newton_raphson(option_type,market_price,S,K,T,r,initial_sigma=0.20):
    if option_type == "call":
        sigma = initial_sigma 
        for i in range(100):

            theoretical_price = call_price(S,K,T,r,sigma)

            error = theoretical_price - market_price

            if abs(error) < pow(10,-8):
                return sigma
            else:
                vega = calculate_greeks(S,K,T,r,sigma,call)["Vega"]
                try:
                    sigma = sigma - error / vega
                except ValueError:
                    print("Convergence not achieved")
                    return 0
    else:
        sigma = initial_sigma 
        for i in range(100):
        
            theoretical_price = call_price(S,K,T,r,sigma)
        
            error = theoretical_price - market_price
        
            if abs(error) < pow(10,-8):
                    return sigma
            else:
                vega = calculate_greeks(S,K,T,r,sigma,call)["Vega"]
                try:
                    sigma = sigma - error / vega
                except ValueError:
                    print("Convergence not achieved")
                    return 0

def bisection(S, K, T, r, market_price,option_type,low=1e-6,high=5.0,max_iterations=200,tolerance=1e-8):
    if option_type == "call":
        for i in range(max_iterations):
            mid = (low + high) / 2

            theoretical_price = call_price(S,K,T,r,mid)

            error = theoretical_price - market_price

            if abs(error) < tolerance:
                return mid
            elif error > 0:
                high = mid
            else:
                low = mid
    else:
        for i in range(max_iterations):
            mid = (low + high) / 2
        
            theoretical_price = call_price(S,K,T,r,mid)
        
            error = theoretical_price - market_price
        
            if abs(error) < tolerance:
                return mid
            elif error > 0:
                high = mid
            else:
                low = mid
        