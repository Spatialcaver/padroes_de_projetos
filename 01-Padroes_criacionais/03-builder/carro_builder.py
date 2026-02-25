class Carro:
    def __init__(self):
        self.pecas = []

    def adicionar_peca(self, peca):
        self.pecas.append(peca)

    def __str__(self):
        return f'Carro com pecas: {', '.join(self.pecas)}'   


class BuilderCarro:
    def __init__(self):
        self.carro = Carro()

    def montar_carroceria(self):
        self.carro.adicionar_peca('Carroceria de Aço')
        return self

    def montar_motor(self):
        self.carro.adicionar_peca('Motor 1.0')
        return self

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


construtor = BuilderCarro()
carro_popular = (construtor.montar_carroceria().montar_motor().montar_pneus(4).montar_teto().montar_portas(4).build())
print(carro_popular)

construtor2 = BuilderCarro()
carro_esportivo = (construtor2.montar_carroceria().montar_motor_turbo().montar_pneus(4).montar_teto_solar().montar_portas(2).build())
print(carro_esportivo, ['Sport'] )
