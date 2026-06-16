import pandas as pd


dados = {
    'Pessoa': range(1, 23),  # Ajustado para 22 pessoas (já que você tem 22 estados civis)
    'Estado_Civil': ['Solteiro', 'Casado', 'Solteiro', 'Divorciado', 'Casado',
                     'Solteiro', 'Viúvo', 'Casado', 'Solteiro', 'Divorciado', 'Namorando',
                     'Casado', 'Solteiro', 'Casado', 'Solteiro', 'Viúvo', 'Enrolado',
                     'Casado', 'Solteiro', 'Divorciado', 'Casado', 'Solteiro']
}

df = pd.DataFrame(dados)

print("\n3. FREQUÊNCIA ABSOLUTA (quantas vezes cada categoria aparece):")
freq_abs = df['Estado_Civil'].value_counts()
for categoria, quantidade in freq_abs.items():
    print(f"{categoria}: {quantidade} pessoas")

