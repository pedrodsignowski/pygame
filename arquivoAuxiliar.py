import pygame
pygame.init()

tela = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)  # Cria a janela
telacomprimento,telaalturain= tela.get_size()
branco=(255,255,255)
vermelho=(255,0,0)
vermelhoBloco=(255,97 ,91)
azulBloco=(147,228,246)
preto=(0,0,0)
verdeBloco=(114,243,140)
amareloBloco=(235,248,109)
mensagemGacha= f'Você tem'
fonte = pygame.font.SysFont('arial', 64,True,False)
meioDaTelaX = telacomprimento/2
meioDaTelaY = telaalturain/2
def centralizarTextos(textos):
    espacamentoPadrao = 100
    alturaTextos=[]
    larguraTextos=[]
    alturaTotal=0
    alturaTextos=fonte.get_height()
    numeroDeBotoes= int(len(textos))
    for texto in textos:
        largura, altura = fonte.size(texto)
        larguraTextos.append(largura)
    espacamentoTotal = (numeroDeBotoes-1)*espacamentoPadrao
    alturaTotal = (alturaTextos*numeroDeBotoes) + espacamentoTotal
    posicoes=[]
    for i in numeroDeBotoes:
        posicoes.append(meioDaTelaX-larguraTextos[i]/2, meioDaTelaY-(alturaTotal/2))
    return posicoes


    #numeroDeBotoes= tamanho(textos)
    #alturaTextos= fonte.pegarAltura()
    #Para cada texto em textos
    #	larguraTextos= larguraTextos.adicionar(fonte.pegarLargura(texto)
    #alturaTotal=0
    #EspacamentosTotal= (nuneroDeBotoes-1)*espacamentoPadrao
    #AlturaTotal = (alturaTextos*numeroDeBotoes) + espacamentoTotal
    #posicoes=[]
    #para cada i em textos;
    #	posições.adicionar[meioDaTelaX-(larguraTextos[i]/2), meioDaTelaY-(alturaTotal/2)]
    #
    #return posicoes
