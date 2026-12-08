import math

from python.src.black_scholes.pricing import calculate_d1_d2
from python.src.black_scholes.distributions import normal_cdf


def calculate_greeks(S, K, T, r, sigma, option_type):

    d1, d2 = calculate_d1_d2(S, K, T, r, sigma)
    if option_type == "call":
        delta = normal_cdf(d1)
        theta = ((-S*normal_cdf(d1)*sigma)/(2*math.sqrt(T)))-(r*K*math.exp(-r*T)*normal_cdf(d2))
        rho = (r*K*math.exp(-r*T)*normal_cdf(d2))
    elif option_type == "put":
        delta = normal_cdf(d1) - 1
        theta = ((-S*normal_cdf(d1)*sigma)/(2*math.sqrt(T)))-(r*K*math.exp(-r*T)*normal_cdf(d2))
        rho = -(r*K*math.exp(-r*T)*normal_cdf(d2))
    gamma = normal_cdf(d1)/(S*sigma*math.sqrt(T))
    vega = normal_cdf(d1)*S*math.sqrt(T)
    return {
        "Delta": delta,
        "Gamma": gamma,
        "Vega": vega,
        "Theta": theta,
        "Rho": rho
    }