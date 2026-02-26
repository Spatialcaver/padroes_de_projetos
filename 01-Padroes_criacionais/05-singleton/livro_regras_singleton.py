import copy

'''
Classe padrão do padrão. 
'''
class LivroDeRegras:

    #instancia definida como None para ser preenchida na primeira chamada no codigo. 
    _instancia = None

    '''
    Definindo metodo de intancia
    '''
    def __new__(cls):

        #validando se já existe um objeto para ser retornado e caso não exista o cria
        if cls._instancia is None:
            print(" ---- Criando livro de regras ----")
            cls._instancia = super().__new__(cls)
            cls._instancia.__livro = ['Livro de regras:', 'Rpg de mesa']

        return cls._instancia

    @property
    def livro(self):
        return copy.deepcopy(self.__livro)

    def __str__(self):
        return f"Livro: {self.livro}"

#primeira instancia do objeto: Aqui o objeto é criado e armazenado, o terminal deve retornar ( ---- Criando livro de regras ----)
jogador1 = LivroDeRegras()

#nada vai ser retornado, pois o porteiro verificou que já existe um objeto ocupando o espaço.
jogador2 = LivroDeRegras()

#criando alterações na instancia


#Exibindo as duas variáveis criadas e as comparando. 
print(f"Objeto jogador 1{jogador1}")
print(f"Objeto jogador 2{jogador2}")

print(f"são iguais?{jogador1 is jogador2}") #Aqui o valor retorna True, pois ambos são uma referencia exata do outro. 