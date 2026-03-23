# Classe que representa um livro
class Livro:
    def __init__(self, id_livro, titulo, autor):
        self.id = id_livro      # número de identificação único
        self.titulo = titulo
        self.autor = autor

    def __str__(self):
        return f"ID: {self.id} | Título: {self.titulo} | Autor: {self.autor}"


# Classe que gerencia o acervo da biblioteca
class Biblioteca:
    def __init__(self):
        # Estrutura de dados: dicionário (tabela hash)
        # Chave: id do livro (int) -> Valor: objeto Livro
        self.livros = {}

    def adicionar_livro(self, id_livro, titulo, autor):
        """Adiciona um novo livro ao acervo."""
        if id_livro in self.livros:
            print(f"Erro: Já existe um livro com o ID {id_livro}.")
            return
        novo_livro = Livro(id_livro, titulo, autor)
        self.livros[id_livro] = novo_livro
        print(f"Livro '{titulo}' adicionado com sucesso.")

    def buscar_por_id(self, id_livro):
        """
        Busca um livro pelo seu número de identificação.
        Retorna o objeto Livro se encontrado, senão retorna None.
        """
        # Acesso direto ao dicionário – O(1) médio
        return self.livros.get(id_livro)

    def remover_livro(self, id_livro):
        """Remove um livro do acervo pelo ID."""
        if id_livro in self.livros:
            del self.livros[id_livro]
            print(f"Livro com ID {id_livro} removido.")
        else:
            print(f"Livro com ID {id_livro} não encontrado.")


# Exemplo de uso
if __name__ == "__main__":
    biblioteca = Biblioteca()

    # Adicionando alguns livros
    biblioteca.adicionar_livro(101, "O Senhor dos Anéis", "J.R.R. Tolkien")
    biblioteca.adicionar_livro(102, "1984", "George Orwell")
    biblioteca.adicionar_livro(103, "Dom Casmurro", "Machado de Assis")

    # Busca por ID
    id_busca = 102
    livro = biblioteca.buscar_por_id(id_busca)
    if livro:
        print(f"\nLivro encontrado: {livro}")
    else:
        print(f"\nNenhum livro com ID {id_busca}.")

    # Busca por ID inexistente
    id_busca = 999
    livro = biblioteca.buscar_por_id(id_busca)
    if livro:
        print(f"Livro encontrado: {livro}")
    else:
        print(f"Nenhum livro com ID {id_busca}.")
