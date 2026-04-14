print("Sistema de análise de pedidos do ifood!\n") #mensagem inicial
#funções
def mostrar_restaurantes(): #função para mostrar os restaurantes disponiveis
    print("Restaurantes disponiveis para adicionar pedidos: \n") 
    print("Restaurante 1: Burguer King")
    print("Restaurante 2: Hot and Roll\n")
#dados
restaurantes = [ #estrutura de dados com lista de dicionarios
    {
       "nome": "Burguer King",
       "pedidos": [],
    },

    {
        "nome": "Hot and Roll",
        "pedidos": [],
    }
]
#processamento
while True:
    #interface e entrada
    mostrar_restaurantes()
    nome_restaurante = str(input("Digite o nome do restaurante (ou 'sair' para finalizar o programa): "))
    #lógica principal
    encontrado = False

    if nome_restaurante.lower() == "sair":#condição de saída
        print("Programa finalizado!")
        break

    for restaurante in restaurantes:
        if restaurante["nome"].lower() == nome_restaurante.lower():#seleciona o restaurante
            quant_pedidos = int(input("\nAdicione a quantidade de pedidos: "))#adiciona quantidade de pedidos
            restaurante["pedidos"].append(quant_pedidos)
            encontrado = True
            break

    if not encontrado:#restrição de entrada inválida
        print("\n[ERRO] Nome incorreto ou restaurante não existe!")


#saída
print(restaurantes)
# quant_pedidos = int(input("Adicione a quantidade de pedidos: "))

# for pedido in restaurantes:
#     pedido["pedidos"].append(quant_pedidos)

#print(pedido)


#while(True):

#print(f"Restaurantes disponíveis para análise: {restaurantes} ")
#print(f"Digite 0 para selecionar {restaurantes[0]} ou 1 para selecionar {restaurantes[1]}" )




