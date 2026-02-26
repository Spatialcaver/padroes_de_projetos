'''
Importando a biblioteca copy para fazer uma cópia profunda (deepcopy) do objeto, com o objetivo de não alterar o objeto original.
'''

import copy


'''
Classe responsavel pela construção do objeto documento, onde é instanciado um objeto com atributos vazios a serem preenchidos
'''
class Documento:
    def __init__(self, titulo, setor, conteudo):
        self.titulo = titulo
        self.setor = setor
        self.conteudo = conteudo
        self.tags = ['Ativos Setor:'] #Tags padrão do padrão Prototype


    '''
    Método responsavel por adicionar tags ao objeto documento.
    '''
    def adicionar_tag(self, tag):
        self.tags.append(tag)

    
    
    '''
    Método responsavel por clonar o objeto documento, com o objetivo de não alterar o objeto original.
    '''
    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Documento(titulo={self.titulo}, setor={self.setor}, conteudo={self.conteudo}, tags={self.tags})"


'''
Declaração do modelo de relatório, onde é instanciado o objeto documento com os atributos padrão sendo passados para o novo objeto de modelo.
'''
modelo_relatorio = Documento('Relatório', 'Ativos', 'Conteudo do relatório')


'''
Novo objeto clonado a partir do modelo de relatorio e adicionando suas tags e atributos de forma personalizada.
'''

relatorio_ti = modelo_relatorio.clone()
relatorio_ti.adicionar_tag('Tecnologia da Informação')
relatorio_ti.titulo = 'Relatório de TI'
relatorio_ti.conteudo = 'Conteudo do relatório de TI'
relatorio_ti.setor = 'TI'


'''
Imprimindo o objeto relatorio_ti.
'''
print(relatorio_ti)


'''
Imprimindo o objeto modelo_relatorio para verificar se ele foi alterado.
'''
print(modelo_relatorio)