import numpy as np

def monte_carlo_option_pricer(S0, K, T, r, sigma, n_simulations=100000):
    
    Z = np.random.standard_normal(n_simulations)
    
   
    ST = S0 * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    
   
    payoffs = np.maximum(ST - K, 0)
    
    
    option_price = np.exp(-r * T) * np.mean(payoffs)
    
    return option_price


S0 = 100   
K = 105     
T = 1.0    
r = 0.05  
sigma = 0.2 

price = monte_carlo_option_pricer(S0, K, T, r, sigma)
print(f"Monte Carlo estimated option price: {price:.4f}")
