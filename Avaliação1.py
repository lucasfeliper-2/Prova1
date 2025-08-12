'''3 - Elabore um programa em Python que leia as duas notas de prova (P1 e P2) e
duas notas de trabalho (T1 e T2) e posteriormente exiba a mensagem ‘Aprovado’
ou ‘Não aprovado’ dependendo dos valores obtidos, conforme as regras de cálculo definidas a seguir:
Média de provas: MP = (P1 + P2)/2
Média de trabalhos: MT = (T1 + T2)/2
Média final: MF = 0,6MP + 0,4MT
Situação:
Se MF ≥ 6,0 → aprovado
Se MF < 6,0 → não aprovado
Usar funções.
'''
#calcular a média das provas
def calcular_media_provas (p1, p2):
    #calcular a media de P1 e P2
    return (p1 + p2) / 2

#calcular a média dos trabalhos
def calcular_media_trabalhos (t1, t2):
    #calcular a media de P1 e P2
    return (t1 + t2) / 2
# Função para calcular a média final ponderada
def calcular_media_final (mp, mt):
    #Calcula a média final com pesos: 0,6(60%) da MP e 0,4(40%) do MT
    return ((0.6 * mp) + (0.4 * mt))

#função para verificar se aluno está aprovado ou não
def verificar_aprovacao(mf):
    # Se a média final for maior ou igual a 6, retorna "Aprovado", senão, "Não aprovado"
    if mf < 6.0:
        #return serve para armazenar a situação (aprovação ou reprovação) na variável 'situacao' e devolvê-la para uso posterior, como exibir a mensagem.
        return ("Você não está aprovado :(")
    else:
        return ("Você está aprovado!! :)")


# Função principal do programa
def main():
    # Solicita ao usuário que digite a nota da prova 1
    p1 = float(input("Digite a nota da prova 1 (P1): "))
    # Solicita ao usuário que digite a nota da prova 2
    p2 = float(input("Digite a nota da prova 2 (P2): "))
    # Solicita ao usuário que digite a nota do trabalho 1
    t1 = float(input("Digite a nota do trabalho 1 (T1): "))
    # Solicita ao usuário que digite a nota do trabalho 2
    t2 = float(input("Digite a nota do trabalho 2 (T2): "))
    # float é utilizado para números flutuantes(ex: 3,14).

    # Calcula a média das provas usando a função
    mp = calcular_media_provas (p1, p2)
    # Calcula a média dos trabalhos usando a função
    mt = calcular_media_trabalhos (t1, t2)
    # Calcula a média final com base nas médias anteriores
    mf = calcular_media_final (mp, mt)

    # Verifica se o aluno está aprovado ou não
    situacao = verificar_aprovacao(mf)

    # Exibe a média final e a situação do aluno
    print(f"\nMédia Final: {mf:.2f}")
    print(f"Situação: {situacao}")

# Chama a função principal para executar o programa
main()
