import math

def normal_pdf(x):
    return (math.exp(-x*x/2)/(math.sqrt(2*math.pi)))

def normal_cdf(x):
    return ((1+math.erf(x/(math.sqrt(2))))/2)