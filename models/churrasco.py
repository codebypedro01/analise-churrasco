from rich import print
from rich.panel import Panel

class Churrasco:
    consumo_carne_individual = 0.4
    preco_kg_carne = 82.40

    def __init__(self, titulo, quantidade):
        self.titulo = titulo
        self.participantes = quantidade

    def __str__(self):
        return f"Esse é {self.titulo} com {self.participantes} pessoas participando."

    def calcular_qtd_carne(self):
        return self.participantes * Churrasco.consumo_carne_individual

    def calcular_custo_total(self):
        return self.calcular_qtd_carne() * self.__class__.preco_kg_carne

    def calcular_custo_individual(self):
        return self.calcular_custo_total() / self.participantes

    def analisar(self):
        conteudo = f"Analisando [green]{self.titulo}[/] com [blue]{self.participantes} convidados[/] "
        conteudo += f"\nCada participante comerá {Churrasco.consumo_carne_individual}Kg e cada Kg custa R${Churrasco.preco_kg_carne:.2f} "
        conteudo += f"\nRecomendo [blue]comprar {self.calcular_qtd_carne():.3f}Kg[/] de carne"
        conteudo += f"\nO custo total será de [green]R${self.calcular_custo_total():,.2f}[/]"
        conteudo += f"\nCada pessoa pagará [green]R${self.calcular_custo_individual():,.2f}[/] para participar."
        caixa = Panel(conteudo, title=self.titulo)
        print(caixa)