'''A classe base recebe os atributos e metodo padrão a ser usado
em todos os meios de entrega que neste
exemplo são (aereo, terrestre e maritimo)'''

class Transporte:
    def __init__(self, distancia, prazo):
        self.distancia = distancia
        self.prazo = prazo


    '''O metodo padrão de calculo de frete é passado como
    um atributonão implementado, pois irá ser subistituido
    pelo objeto filho ao qual for referenciado no construtor'''
    def calcular_frete(self):
        raise NotImplementedError ('Subclasses se encarregam de preenceher')
    

    '''A criação dos objetos filhos herdando os atributos do pai
    e sobrescrevendo o metodo padrão de acordo com suas proprias
    regras de negocio'''
class Aereo(Transporte):
    
    '''Metodo padrão sendo sobrescrito com a regra de negocio propria da categoria'''
    def calcular_frete(self):
        self.prazo = 2
        valor_km = 10.00
        total_frete = valor_km * self.distancia
        return f"[Aereo], o frete areo para a distancia de {self.distancia} com o prazo de {self.prazo} dias, fica no valor de {total_frete}"
    

class Maritimo(Transporte):
    def calcular_frete(self):
        self.prazo = 7
        valor_km = 07.00
        total_frete = valor_km * self.distancia
        return f"[Maritimo], o frete maritimo para a distancia de {self.distancia} com o prazo de {self.prazo} dias, fica no valor de {total_frete}"
    

class Terrestre(Transporte):
    def calcular_frete(self):
        self.prazo = 12
        valor_km = 05.00
        total_frete = valor_km * self.distancia
        return f"[TERRESTRE], o frete terrestre para a distancia de {self.distancia} com o prazo de {self.prazo} dias, fica no valor de {total_frete}"
    


'''Criação da classe construtora'''
class FactoryTransporte:

    '''Função responsavél pela implantação e escolha do metodo de entrega, 
    a adição do atributo [tipo] é usada como chave do tipo de entrega
    a ser executada e seus atributos calculados.'''
    def criar_rota(tipo, distancia, prazo):

        if tipo == 'aereo':
            return Aereo(distancia, prazo)
        
        elif tipo == 'maritimo':
            return Maritimo(distancia, prazo)
        
        elif tipo == 'terrestre':
            return Terrestre(distancia, prazo)
        
        else:
            return None
    

'''
Declaração dos tipos de entrega, onde é chamado o a classe
construtora instanciando seu modulo de criação com os atributos
esperados.
'''
entrega_aerea = FactoryTransporte.criar_rota('aereo', 20, 2)

'''
Print para visualização do resultado do
calculo do meio de entrega escolhido
'''
print(entrega_aerea.calcular_frete()) 


'''Sempre deve ser passados os argumentos esperados na classe pai, após o tipo
escolhido no metodo de criação da rota'''
entrega_maritima = FactoryTransporte.criar_rota('maritimo', 20, 7) #Neste caso o tipo é 'maritimo' e os atributos são 20(distancia) e 2(prazo)
print(entrega_maritima.calcular_frete())

entrega_terrestre = FactoryTransporte.criar_rota('terrestre', 20, 12 )
print(entrega_terrestre.calcular_frete())