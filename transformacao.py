
def gerar_mensagem_personalizada(usuario):
    """Cria uma mensagem baseada no nome e limite do usuário."""
    nome = usuario['name']
    limite = usuario['account']['limit']
    
    if limite > 5000:
        return f"Olá {nome}, você tem um excelente limite! Confira nossas opções de investimento VIP."
    else:
        return f"Olá {nome}, que tal dicas de como usar seu limite de R$ {limite:.2f} de forma inteligente?"