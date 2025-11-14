# imoveis.py

class Imovel:
    def __init__(self, tipo, valor_base):
        self.tipo = tipo
        self.valor_base = valor_base

    def calcular_aluguel(self):
        """Método genérico. As classes filhas vão sobrescrever."""
        return self.valor_base


class Apartamento(Imovel):
    def __init__(self, quartos, garagem, tem_criancas):
        # Apartamento com 1 quarto: 700,00
        super().__init__("Apartamento", 700.0)
        self.quartos = quartos
        self.garagem = garagem
        self.tem_criancas = tem_criancas

    def calcular_aluguel(self):
        valor = self.valor_base

        # Se tiver 2 quartos, acrescenta 200,00
        if self.quartos == 2:
            valor += 200.0

        # Garagem acrescenta 300,00
        if self.garagem:
            valor += 300.0

        # Desconto de 5% se NÃO tiver crianças
        if not self.tem_criancas:
            valor *= 0.95

        return valor


class Casa(Imovel):
    def __init__(self, quartos, garagem):
        # Casa com 1 quarto: 900,00
        super()._init_("Casa", 900.0)
        self.quartos = quartos
        self.garagem = garagem

    def calcular_aluguel(self):
        valor = self.valor_base

        # Se tiver 2 quartos, acrescenta 250,00
        if self.quartos == 2:
            valor += 250.0

        # Garagem acrescenta 300,00
        if self.garagem:
            valor += 300.0

        return valor


class Estudio(Imovel):
    def __init__(self, quantidade_vagas):
        # Estúdio: 1200,00
        super().__init__("Estúdio", 1200.0)
        self.quantidade_vagas = quantidade_vagas

    def calcular_aluguel(self):
        valor = self.valor_base

        # 2 vagas = 250,00 no total
        if self.quantidade_vagas >= 2:
            valor += 250.0

            # Se tiver mais de 2 vagas, cada extra custa 60,00
            if self.quantidade_vagas > 2:
                extras = self.quantidade_vagas - 2
                valor += extras * 60.0

        return valor 
    