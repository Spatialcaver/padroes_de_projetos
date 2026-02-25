'''
A classe base Abstrata apenas é criada sem a necessidade de implementação
pois seus atributos e metodos serão sobrescritos pelas classes filhas
'''

class Rota:
    def criar_rota(self):
        raise NotImplementedError('séra preenchido no ató da escolha da familia')


'''
Classe responsavel pela base de criação dos documentos fiscais
'''
class NotaFiscal:
    def criar_documento(self):
        raise NotImplementedError("séra preenchido no ató da escolha da familia")


'''
Classe base responsavel pela criação dos transportes
'''
class Transporte(Rota):
    def __init__(self,distancia, prazo, moeda = 'R$', multiplicador = 1.0, mensagem = '' ):
        self.distancia = distancia
        self.prazo = prazo 
        self.moeda = moeda
        self.multiplicador = multiplicador
        self.mensagem = mensagem

    def calcular_frete(self):
        self.prazo = 0
        valor_km = 0
        total_frete = self.distancia *valor_km
        raise NotImplementedError('séra preenchido no ató da escolha da familia')


'''
Classe filha responsavel pela criação dos transportes terrestres
'''
class RotaTerrestre(Transporte):
    def calcular_frete(self):
        self.prazo = 12
        valor_km = 05.00
        total_frete = (self.distancia * valor_km) * self.multiplicador
        return f'{self.mensagem} | [Rota Terrestre] Custo: {self.moeda} {total_frete:.2f}'


'''
Classe filha responsavel pela criação dos transportes aéreos
'''
class RotaAerea(Transporte):
    def calcular_frete(self):
        self.prazo = 2
        valor_km = 12.00
        total_frete = (self.distancia * valor_km) * self.multiplicador
        return f'{self.mensagem} | [Rota Aerea] Custo: {self.moeda} {total_frete:.2f}'


'''
Classe filha responsavel pela criação dos transportes maritimos
'''
class RotaMaritima(Transporte):
    def calcular_frete(self):
        self.prazo = 7
        valor_km = 07.00
        total_frete = self.distancia * valor_km
        return f'[Rota Maritima] {total_frete}'
    
'''
Classe filha responsavel pela criação dos documentos fiscais nacionais
'''
class NotaNacional(NotaFiscal):
    def criar_documento(self):
        return f'[Nota Nacional] - Documento fiscal nacional'

'''
Classe filha responsavel pela criação dos documentos fiscais internacionais
'''    
class NotaInternacional(NotaFiscal):
    def criar_documento(self):
        return '[Nota Internacional] - Documento fiscal internacional'

'''
Classe base responsavel pela criação das fabricas(familias de produtos)
'''
class FabricaLogistica:
    def criar_rota(self, distancia, prazo, total_frete):
        pass
    
    def criar_nota(self):
        pass


'''
Classe filha responsavel pela criação das familias de produtos nacionais
'''
class FabricaNacional(FabricaLogistica):
    def criar_rota(self, tipo, distancia, prazo):
        if tipo == 'terrestre':
            return RotaTerrestre(distancia, prazo, moeda='R$', multiplicador=1.0, mensagem="Viajando pelo brasil")
        elif tipo == 'aerea':
            return RotaAerea(distancia, prazo, moeda='R$', multiplicador=1.0, mensagem="Viajando pelo brasil")
        elif tipo == 'maritima':
            return RotaMaritima(distancia, prazo, moeda='R$', multiplicador=1.0, mensagem="Viajando pelo brasil")
        else:
            return None

    def criar_nota(self):
        return NotaNacional().criar_documento()
   

'''
Classe filha responsavel pela criação das familias de produtos internacionais
'''
class FabricaInternacional(FabricaLogistica):
    def criar_rota(self, tipo, distancia, prazo):
    
        if tipo == 'terrestre':
            return RotaTerrestre(distancia, prazo, moeda='$', multiplicador=5.14, mensagem="Viajando pelo mundo")
        elif tipo == 'aerea':
            return RotaAerea(distancia, prazo, moeda='$', multiplicador=5.14, mensagem="Viajando pelo mundo")
        elif tipo == 'maritima':
            return RotaMaritima(distancia, prazo, moeda='$', multiplicador=5.14, mensagem="Viajando pelo mundo")
        else:
            return None

    def criar_nota(self):
        return NotaInternacional().criar_documento()


'''
Declaração dos tipos de entrega, onde é chamado o a classe
construtora instanciando seu modulo de criação com os atributos
esperados.
'''
nova_entrega_terrestre_nacional = FabricaNacional().criar_rota('terrestre', 20, 12)
doc_nova_entrega_terrestre_nacional = FabricaNacional().criar_nota()
print(nova_entrega_terrestre_nacional.calcular_frete())
print(doc_nova_entrega_terrestre_nacional)

nova_entrega_aerea_nacional = FabricaNacional().criar_rota('aerea', 20, 12)
doc_nova_entrega_aerea_nacional = FabricaNacional().criar_nota()
print(nova_entrega_aerea_nacional.calcular_frete())
print(doc_nova_entrega_aerea_nacional)

nova_entrega_maritima_nacional = FabricaNacional().criar_rota('maritima', 20, 12)
doc_nova_entrega_maritima_nacional = FabricaNacional().criar_nota()
print(nova_entrega_maritima_nacional.calcular_frete())
print(doc_nova_entrega_maritima_nacional)

nova_entrega_terrestre_internacional = FabricaInternacional().criar_rota('terrestre', 20, 12)
doc_nova_entrega_terrestre_internacional = FabricaInternacional().criar_nota()
print(nova_entrega_terrestre_internacional.calcular_frete())
print(doc_nova_entrega_terrestre_internacional)

nova_entrega_aerea_internacional = FabricaInternacional().criar_rota('aerea', 20, 12)
doc_nova_entrega_aerea_internacional = FabricaInternacional().criar_nota()
print(nova_entrega_aerea_internacional.calcular_frete())
print(doc_nova_entrega_aerea_internacional)

nova_entrega_maritima_internacional = FabricaInternacional().criar_rota('maritima', 20, 12)
doc_nova_entrega_maritima_internacional = FabricaInternacional().criar_nota()
print(nova_entrega_maritima_internacional.calcular_frete())
print(doc_nova_entrega_maritima_internacional)

