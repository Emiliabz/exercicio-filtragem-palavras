  Exercício 10: Filtragem de Palavras (NLP)  # Frase para teste
frase = "Aprender Python aqui na Alura é muito bom"

# Limpeza da pontuação (tratando vírgula, ponto, exclamação e interrogação)
frase_limpa = frase.replace(',', ' ').replace('.', ' ').replace('!', ' ').replace('?', ' ')

# Transformando a frase em uma lista de palavras
palavras = frase_limpa.split()

# Filtrando palavras com tamanho >= 5 usando lambda e filter
# O filter retorna um objeto, então convertemos para list()
filtro = list(filter(lambda x: len(x) >= 5, palavras))

# Exibindo o resultado
print(f"Palavras com 5 ou mais caracteres: {filtro}")