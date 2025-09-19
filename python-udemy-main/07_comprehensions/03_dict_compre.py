# Base INR prices
tea_prices_inr = {
    "Masala Chai": 40,
    "Green Tea": 50,
    "Lemon Tea": 200
}

# Exchange rates
exchange_rates = {
    "USD": 80,
    "EUR": 90,
    "GBP": 100
}

# Convert INR to multiple currencies
tea_prices_foreign = {
    tea: {
        currency: round(pprice / rate, 2)
        for currency, rate in exchange_rates.items()
    }
    for tea, pprice in tea_prices_inr.items()
}

print(tea_prices_foreign)
