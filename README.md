# Monte-carlo-option
Monte Carlo pricer for a European call option.

    Parameters:
    S0 : float
        Initial stock price
    K : float
        Strike price
    T : float
        Time to maturity (in years)
    r : float
        Risk-free interest rate
    sigma : float
        Volatility of the underlying asset
    n_simulations : int
        Number of Monte Carlo simulations

    Returns:
    float
        Estimated option price
