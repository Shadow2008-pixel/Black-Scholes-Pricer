import math

from python.src.black_scholes.pricing import calculate_d1_d2
from python.src.black_scholes.distributions import normal_cdf


def calculate_greeks(S, K, T, r, sigma, option_type):

    # Calculate d1 and d2
    d1, d2 = calculate_d1_d2(S, K, T, r, sigma)

    # Calculate Delta
    if option_type == "call":
        delta = normal_cdf(d1)
    elif option_type == "put":
        delta = normal_cdf(d1) - 1
    # Calculate Gamma
        gamma = normal_cdf(d1)/(S*sigma*math.sqrt(T))
    # Calculate Vega
        vega = normal_cdf(d1)*S*math.sqrt(T)
    # Calculate Theta
    if option_type == "call":
        theta = ((-S*normal_cdf(d1)*sigma)/(2*math.sqrt(T)))-(r*K*math.exp(-r*T)*normal_cdf(d2))
    elif option_type == "put":
        theta = ((-S*normal_cdf(d1)*sigma)/(2*math.sqrt(T)))-(r*K*math.exp(-r*T)*normal_cdf(d2))
    # Calculate Rho
    if option_type == "call":
            rho = (r*K*math.exp(-r*T)*normal_cdf(d2))
    elif option_type == "put":
            rho = -(r*K*math.exp(-r*T)*normal_cdf(d2))
    return {
        "Delta": delta,
        "Gamma": gamma,
        "Vega": vega,
        "Theta": theta,
        "Rho": rho
    }