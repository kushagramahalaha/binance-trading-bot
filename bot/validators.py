def validate_order_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    valid_sides = ['BUY', 'SELL']
    valid_types = ['MARKET', 'LIMIT']
    
    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
        
    if order_type.upper() not in valid_types:
        raise ValueError(f"Invalid type: {order_type}. Must be 'MARKET' or 'LIMIT'.")
        
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
        
    if order_type.upper() == 'LIMIT':
        if price is None or price <= 0:
            raise ValueError("Price is required and must be greater than 0 for LIMIT orders.")
            
    return {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': order_type.upper(),
        'quantity': float(quantity),
        'price': float(price) if price else None
    }
