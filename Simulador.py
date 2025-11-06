
# Simulador de Lançamento de Projétil - Versão Simples
# Importando bibliotecas necessárias
import numpy as np
import matplotlib.pyplot as plt
from math import sin, cos, tan, radians, sqrt

# Função principal do simulador
def simulador_projetil():
    """
    Simulador de lançamento de projétil com interface interativa
    Calcula e exibe trajetória, alcance, altura máxima e tempo de voo
    """
    
    print("=" * 60)
    print("SIMULADOR DE LANÇAMENTO DE PROJÉTIL")
    print("=" * 60)
    print()
    
    # Entrada de dados do usuário
    try:
        velocidade_inicial = float(input("Digite a velocidade inicial (m/s): "))
        angulo_graus = float(input("Digite o ângulo de lançamento (graus): "))
        
        # Validação de entrada
        if velocidade_inicial <= 0:
            print("Erro: A velocidade deve ser maior que zero!")
            return
        if angulo_graus < 0 or angulo_graus > 90:
            print("Erro: O ângulo deve estar entre 0 e 90 graus!")
            return
            
    except ValueError:
        print("Erro: Por favor, digite valores numéricos válidos!")
        return
    
    # Constantes
    g = 9.81  # Aceleração da gravidade (m/s²)
    
    # Conversão do ângulo para radianos
    angulo_rad = radians(angulo_graus)
    
    # Cálculos principais
    # Tempo de voo
    tempo_voo = (2 * velocidade_inicial * sin(angulo_rad)) / g
    
    # Alcance máximo
    alcance = (velocidade_inicial ** 2 * sin(2 * angulo_rad)) / g
    
    # Altura máxima
    altura_maxima = (velocidade_inicial ** 2 * (sin(angulo_rad)) ** 2) / (2 * g)
    
    # Criando array de pontos para a trajetória
    num_pontos = 100
    x = np.linspace(0, alcance, num_pontos)
    
    # Equação da trajetória: y = x*tan(θ) - (g*x²)/(2*v₀²*cos²(θ))
    y = x * tan(angulo_rad) - (g * x ** 2) / (2 * velocidade_inicial ** 2 * (cos(angulo_rad)) ** 2)
    
    # Exibindo resultados
    print("\n" + "=" * 60)
    print("RESULTADOS DA SIMULAÇÃO")
    print("=" * 60)
    print(f"Velocidade inicial: {velocidade_inicial:.2f} m/s")
    print(f"Ângulo de lançamento: {angulo_graus:.2f}°")
    print(f"Tempo de voo: {tempo_voo:.2f} segundos")
    print(f"Alcance máximo: {alcance:.2f} metros")
    print(f"Altura máxima: {altura_maxima:.2f} metros")
    print("=" * 60)
    
    # Criando o gráfico
    plt.figure(figsize=(12, 6), dpi=100)
    
    # Plotando a trajetória
    plt.plot(x, y, 'b-', linewidth=2.5, label='Trajetória do projétil')
    
    # Marcando pontos importantes
    plt.plot(0, 0, 'go', markersize=10, label='Ponto de lançamento')
    plt.plot(alcance/2, altura_maxima, 'ro', markersize=10, label='Altura máxima')
    plt.plot(alcance, 0, 'mo', markersize=10, label='Ponto de queda')
    
    # Linha do solo
    plt.axhline(y=0, color='brown', linestyle='--', linewidth=1.5, alpha=0.5)
    
    # Configurações do gráfico
    plt.xlabel('Distância horizontal (m)', fontsize=12, fontweight='bold')
    plt.ylabel('Altura (m)', fontsize=12, fontweight='bold')
    plt.title(f'Trajetória do Projétil\nv₀ = {velocidade_inicial} m/s | θ = {angulo_graus}°', 
              fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(loc='best', fontsize=10)
    
    # Ajustando os limites do gráfico
    plt.xlim(-alcance*0.05, alcance*1.05)
    plt.ylim(-altura_maxima*0.1, altura_maxima*1.2)
    
    # Adicionando anotações
    plt.annotate(f'Alcance: {alcance:.2f} m', 
                 xy=(alcance, 0), xytext=(alcance*0.7, altura_maxima*0.3),
                 arrowprops=dict(arrowstyle='->', color='purple', lw=1.5),
                 fontsize=10, bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.annotate(f'h_máx: {altura_maxima:.2f} m', 
                 xy=(alcance/2, altura_maxima), xytext=(alcance*0.3, altura_maxima*1.1),
                 arrowprops=dict(arrowstyle='->', color='red', lw=1.5),
                 fontsize=10, bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig('trajetoria_projetil.png', dpi=150, bbox_inches='tight')
    print("\nGráfico salvo como 'trajetoria_projetil.png'")
    plt.show()
    
    # Opção de criar tabela de dados
    criar_tabela = input("\nDeseja ver a tabela de posições? (s/n): ").lower()
    if criar_tabela == 's':
        print("\n" + "=" * 60)
        print(f"{'Tempo (s)':^15} | {'Posição X (m)':^15} | {'Posição Y (m)':^15}")
        print("=" * 60)
        
        # Criando pontos no tempo
        tempos = np.linspace(0, tempo_voo, 11)
        for t in tempos:
            pos_x = velocidade_inicial * cos(angulo_rad) * t
            pos_y = velocidade_inicial * sin(angulo_rad) * t - 0.5 * g * t ** 2
            if pos_y >= 0:  # Só mostra enquanto está no ar
                print(f"{t:^15.2f} | {pos_x:^15.2f} | {pos_y:^15.2f}")
        print("=" * 60)

# Executar o simulador
if __name__ == "__main__":
    simulador_projetil()
    
    # Opção de fazer outra simulação
    while True:
        repetir = input("\nDeseja fazer outra simulação? (s/n): ").lower()
        if repetir == 's':
            print("\n")
            simulador_projetil()
        else:
            print("\nObrigado por usar o simulador! Até logo!")
            break



