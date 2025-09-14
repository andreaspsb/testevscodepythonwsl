import pandas as pd
import sys

def main():
    """Função principal para testar o ambiente."""
    print("Olá do ambiente Python no WSL!")

    # Criar um DataFrame simples do pandas
    data = {'Nome': ['Ana', 'Bruno', 'Carlos'], 'Idade': [28, 34, 29]}
    df = pd.DataFrame(data)

    print("\nDataFrame criado com sucesso:")
    print(df)

    print(f"\nVersão do Pandas: {pd.__version__}")
    print(f"Executável Python: {sys.executable}")

if __name__ == "__main__":
    main()