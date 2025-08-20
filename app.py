from modelos.cafeteria import Cafeteria

cafeteria_livraria = Cafeteria('book coffee', 'comunidade')
cafeteria_livraria.receber_avaliacao('Gui', 10)
cafeteria_livraria.receber_avaliacao('Cabral', 7)

def main():
    Cafeteria.listar_cafeterias()

if __name__ == '__main__':
    main()