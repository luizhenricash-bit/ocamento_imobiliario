# orcamento.py

import csv


class Orcamento:
    def __init__(self, imovel, numero_parcelas_contrato):
        self.imovel = imovel
        self.numero_parcelas_contrato = numero_parcelas_contrato
        self.valor_contrato = 2000.0  # valor fixo do contrato

    def calcular(self):
        """Calcula o valor do aluguel e o valor da parcela do contrato."""
        aluguel = self.imovel.calcular_aluguel()
        valor_parcela_contrato = self.valor_contrato / self.numero_parcelas_contrato
        return aluguel, valor_parcela_contrato

    def gerar_csv_12_meses(self, nome_arquivo="orcamento_12_meses.csv"):
        """Gera um CSV com as 12 parcelas do orçamento."""
        aluguel, valor_parcela = self.calcular()

        with open(nome_arquivo, mode="w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo, delimiter=";")
            escritor.writerow(["mes", "valor_aluguel", "parcela_contrato", "total_mes"])

            for mes in range(1, 13):
                if mes <= self.numero_parcelas_contrato:
                    parcela = valor_parcela
                else:
                    parcela = 0.0

                total = aluguel + parcela
                escritor.writerow(
                    [mes, f"{aluguel:.2f}", f"{parcela:.2f}", f"{total:.2f}"]
                )
