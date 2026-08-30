"""
# Lista 4 Algoritmos - Recursividade

"""


# 1. MDC (Máximo Divisor Comum) - Algoritmo de Euclides recursivo
def mdc(a, b):

    if b == 0:
        return a
    return mdc(b, a % b)


# 2. Potência (x elevado a n) de forma recursiva
def potencia(x, n):

    if n == 0:
        return 1
    return x * potencia(x, n - 1)


# 3. Inverter uma string de forma recursiva
def inverter_string(s):

    if len(s) <= 1:
        return s
    return inverter_string(s[1:]) + s[0]


# 4. Verificar se uma string é um palíndromo (recursivo)
def eh_palindromo(s):

    s = ''.join(c.lower() for c in s if c.isalnum())

    def _verifica(s):
        if len(s) <= 1:
            return True
        if s[0] != s[-1]:
            return False
        return _verifica(s[1:-1])

    return _verifica(s)


# 5. Soma dos dígitos de um número inteiro positivo (recursivo)
def soma_digitos(n):

    if n < 10:
        return n
    return n % 10 + soma_digitos(n // 10)


# 6. Encontrar todos os anagramas (permutações) de uma string
def anagramas(s):

    if len(s) <= 1:
        return [s]

    resultado = []
    for i, letra in enumerate(s):
        restante = s[:i] + s[i + 1:]
        for sub_anagrama in anagramas(restante):
            resultado.append(letra + sub_anagrama)

    return resultado


if __name__ == "__main__":
    print("1. MDC de 48 e 18:", mdc(48, 18))

    print("2. 2 elevado a 10:", potencia(2, 10))

    print("3. Inverso de 'python':", inverter_string("python"))

    print("4. 'arara' é palíndromo?", eh_palindromo("arara"))
    print("   'Anotaram a data da maratona' é palíndromo?",
          eh_palindromo("Anotaram a data da maratona"))
    print("   'python' é palíndromo?", eh_palindromo("python"))

    print("5. Soma dos dígitos de 12345:", soma_digitos(12345))

    print("6. Anagramas de 'abc':", anagramas("abc"))
