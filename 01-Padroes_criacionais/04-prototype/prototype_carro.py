import copy

'''
O padrão builder é utilizado para construir objetos complexos passo a passo.
Ele permite que o mesmo processo de construção produza diferentes representações.
'''


'''
Classe base responsavel pela  da planta do objeto a ser construido, onde é instanciado um objeto com atributos vazios a serem preenchidos
de acordo com a necessidade de cada modelo de objeto a ser criado.
'''
class Carro:
    def __init__(self):
        self.pecas = []

    def adicionar_peca(self, peca):
        self.pecas.append(peca)

         
    def clone(self): #INCLUINDO O PADRÃO PROTOTYPE NA CRIAÇÃO DO OBJETO
        return copy.deepcopy(self)

    def __str__(self):
        return f'Carro com pecas: {', '.join(self.pecas)}'   


'''
Classe responsavel pela construção dos carros, onde é instanciado um objeto com atributos vazios a serem preenchidos
de acordo com a necessidade de cada modelo de objeto a ser criado.
'''
class BuilderCarro:
    def __init__(self):
        self.carro = Carro()


    '''
    Aqui se iniciam os metodos responsaveis pela construção parcial do objeto, e serão setados como Atributos no objeto carro.
    '''
    def montar_carroceria(self):
        self.carro.adicionar_peca('Carroceria de Aço')
        return self


    '''
    São criados os "componentes" onde podem ou não ser adicionados ao objeto carro de acordo com a necessidade de cada modelo de objeto a ser criado.
    '''
    def montar_motor(self):
        self.carro.adicionar_peca('Motor 1.0')
        return self


    '''
    Exemplo de parte ou peça que pode ou não ser adicionada ao objeto carro de acordo com a necessidade de cada modelo de objeto
    a ser criado, pois motor turbo não é padrão em todos os carros.
    '''
    def montar_motor_turbo(self):
        self.carro.adicionar_peca('Motor 2.0 Turbo')
        return self


    def montar_pneus(self, qtd_pneus):
        self.carro.adicionar_peca(f'{qtd_pneus} Pneus')
        return self

    def montar_teto(self):
        self.carro.adicionar_peca('Teto Padrão')
        return self

    def montar_teto_solar(self):
        self.carro.adicionar_peca('Teto solar')
        return self


    def montar_portas(self, quantidade_portas):
        self.carro.adicionar_peca(f'{quantidade_portas} Portas')
        return self

   


    '''
    Aqui se inicia a validação dos atributos do objeto carro, onde é verificado se todos os atributos necessarios foram preenchidos
    de acordo com a necessidade de cada modelo de objeto a ser criado, da mesma forma que existem atributos que podem ou não ser adicionados
    ao objeto carro, existem atributos que são obrigatorios para a construção do objeto carro, para que o objeto carro seja construido de forma valida,
    neste caso são todas as partes vitais de um carro, como portas, pneus, motor, carroceria e teto.
    '''
    def build(self):
        tem_pneus = any('pneus' in peca.lower() for peca in self.carro.pecas)
        tem_motor = any('motor' in peca.lower() for peca in self.carro.pecas)
        tem_carroceria = any('carroceria' in peca.lower() for peca in self.carro.pecas)
        tem_teto = any('teto' in peca.lower() for peca in self.carro.pecas)
        tem_portas = any('portas' in peca.lower() for peca in self.carro.pecas)
        if not tem_pneus:
            raise ValueError('Carro sem pneus')
        if not tem_motor:
            raise ValueError('Carro sem motor')
        if not tem_carroceria:
            raise ValueError('Carro sem carroceria')
        if not tem_teto:
            raise ValueError('Carro sem teto')
        if not tem_portas:
            raise ValueError('Carro sem portas')
        
        return self.carro


'''
Declaração dos tipos de carros a serem construidos, onde é chamado o a classe
construtora instanciando seu modulo de criação com os atributos
esperados.
'''

'''
Instanciando o builder e chamando os metodos de construção do objeto carro popular (padrão).
'''
construtor = BuilderCarro() #DEFININDO O CONSTRUTOR PADRÃO
carro_popular_base = (construtor.montar_carroceria().montar_motor().montar_pneus(4).montar_teto().montar_portas(4).build())

clone_popular1 = carro_popular_base.clone() #criando os Prototypes (clones)
print(clone_popular1)


'''
Instanciando o builder e chamando os metodos de construção do objeto carro esportivo (turbo).
'''

carro_esportivo_base = (construtor.montar_carroceria().montar_motor_turbo().montar_pneus(4).montar_teto_solar().montar_portas(2).build())

clone_esportivo1 = carro_esportivo_base.clone() #criando os Prototypes (clones)
print(clone_esportivo1)