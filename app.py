
def calcular_precio(monto, cliente):
    if cliente == "VIP" and monto > 100:
        return monto * 0.8
    elif cliente == "VIP":
        return monto * 0.9
    else:
        return monto