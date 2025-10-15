import csv

# Classe principal que representa um imóvel qualquer
class Imovel:
    def __init__(self, tipo):
        self.tipo = tipo
        self.valor_aluguel = 0

    # Método que será sobrescrito nas subclasses
    def calcular_valor(self):
        pass


# Classe para apartamentos
class Apartamento(Imovel):
    def __init__(self, quartos, tem_garagem, possui_criancas):
        super().__init__('Apartamento')
        self.quartos = quartos
        self.tem_garagem = tem_garagem
        self.possui_criancas = possui_criancas

    def calcular_valor(self):
        base = 700

        if self.quartos == 2:
            base += 200

        if self.tem_garagem:
            base += 300

        if not self.possui_criancas:
            base *= 0.95  # 5% de desconto

        self.valor_aluguel = base
        return base


# Classe para casas
class Casa(Imovel):
    def __init__(self, quartos, tem_garagem):
        super().__init__('Casa')
        self.quartos = quartos
        self.tem_garagem = tem_garagem

    def calcular_valor(self):
        base = 900

        if self.quartos == 2:
            base += 250

        if self.tem_garagem:
            base += 300

        self.valor_aluguel = base
        return base


# Classe para estúdios
class Estudio(Imovel):
    def __init__(self, numero_vagas):
        super().__init__('Estúdio')
        self.numero_vagas = numero_vagas

    def calcular_valor(self):
        base = 1200

        if self.numero_vagas > 0:
            base += 250  # até 2 vagas

            if self.numero_vagas > 2:
                vagas_extras = self.numero_vagas - 2
                base += vagas_extras * 60

        self.valor_aluguel = base
        return base


def gerar_csv(valor_mensal):
    contrato = 2000
    parcelas_contrato = 5

    with open('orcamento.csv', 'w', newline='') as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(['Mês', 'Valor total (aluguel + contrato)'])

        for mes in range(1, 13):
            total_mes = valor_mensal
            if mes <= parcelas_contrato:
                total_mes += contrato / parcelas_contrato
            escritor.writerow([f'Mês {mes}', f'R$ {total_mes:.2f}'])

    print("Arquivo 'orcamento.csv' foi gerado com sucesso!")


def main():
    print("=== Bem-vindo à Imobiliária R.M ===")
    tipo_imovel = input("Qual tipo de imóvel deseja alugar? (apartamento, casa, estúdio): ").strip().lower()

    if tipo_imovel == 'apartamento':
        try:
            quartos = int(input("Quantos quartos (1 ou 2)? "))
            garagem = input("Deseja garagem? (sim/não): ").strip().lower() == 'sim'
            criancas = input("Possui crianças? (sim/não): ").strip().lower() == 'sim'

            imovel = Apartamento(quartos, garagem, criancas)
        except:
            print("Entrada inválida para número de quartos.")
            return

    elif tipo_imovel == 'casa':
        try:
            quartos = int(input("Quantos quartos (1 ou 2)? "))
            garagem = input("Deseja garagem? (sim/não): ").strip().lower() == 'sim'

            imovel = Casa(quartos, garagem)
        except:
            print("Entrada inválida.")
            return

    elif tipo_imovel == 'estúdio' or tipo_imovel == 'estudio':
        try:
            vagas = int(input("Quantas vagas de estacionamento? "))
            imovel = Estudio(vagas)
        except:
            print("Por favor, digite um número válido.")
            return

    else:
        print("Tipo de imóvel inválido. Tente novamente.")
        return

    valor = imovel.calcular_valor()

    print("\n--- ORÇAMENTO GERADO ---")
    print(f"Tipo de imóvel: {imovel.tipo}")
    print(f"Valor mensal do aluguel: R$ {valor:.2f}")
    print("Contrato imobiliário: R$ 2.000,00 (parcelável em até 5x)")
    print("------------------------")

    gerar_csv(valor)


if __name__ == '__main__':
    main()
