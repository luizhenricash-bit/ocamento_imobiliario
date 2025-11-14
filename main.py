# main.py

from imoveis import Apartamento, Casa, Estudio
from orcamento import Orcamento


def escolher_imovel():
    print("=== SISTEMA DE ORÇAMENTO DE ALUGUEL - IMOBILIÁRIA R.M ===")
    print("1 - Apartamento")
    print("2 - Casa")
    print("3 - Estúdio")
    opcao = int(input("Escolha o tipo de imóvel: "))

    if opcao == 1:
        print("\n--- Cadastro de Apartamento ---")
        quartos = int(input("Quantidade de quartos (1 ou 2): "))
        garagem = input("Deseja garagem? (s/n): ").strip().lower() == "s"
        tem_criancas = input("Possui crianças? (s/n): ").strip().lower() == "s"
        return Apartamento(quartos, garagem, tem_criancas)

    elif opcao == 2:
        print("\n--- Cadastro de Casa ---")
        quartos = int(input("Quantidade de quartos (1 ou 2): "))
        garagem = input("Deseja garagem? (s/n): ").strip().lower() == "s"
        return Casa(quartos, garagem)

    elif opcao == 3:
        print("\n--- Cadastro de Estúdio ---")
        vagas = int(input("Quantidade de vagas de estacionamento: "))
        return Estudio(vagas)

    else:
        print("Opção inválida! Encerrando.")
        return None


def main():
    imovel = escolher_imovel()
    if imovel is None:
        return

    print("\n--- Contrato ---")
    parcelas = int(input("Número de parcelas do contrato (1 a 5): "))

    if parcelas < 1 or parcelas > 5:
        print("Número de parcelas inválido. Deve ser entre 1 e 5.")
        return

    orcamento = Orcamento(imovel, parcelas)
    aluguel, parcela_contrato = orcamento.calcular()

    print("\n=== ORÇAMENTO GERADO ===")
    print(f"Tipo de imóvel: {imovel.tipo}")
    print(f"Valor do aluguel mensal: R$ {aluguel:.2f}")
    print(f"Valor total do contrato: R$ 2000.00")
    print(f"Contrato parcelado em {parcelas}x de R$ {parcela_contrato:.2f}")

    gerar_csv = input(
        "\nDeseja gerar o arquivo CSV com os 12 meses do orçamento? (s/n): "
    ).strip().lower()

    if gerar_csv == "s":
        orcamento.gerar_csv_12_meses()
        print("Arquivo 'orcamento_12_meses.csv' gerado na pasta do projeto.")

    print("\nFim da simulação. Obrigado por utilizar o sistema de orçamento!")


if __name__ == "__main__":
    main()
