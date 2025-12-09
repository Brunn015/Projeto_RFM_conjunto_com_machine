import pandas as pd

def otimizador(caminho_arquivo):
   
    #carregando o dataset cheio de bagulho
    dataset = pd.read_csv(caminho_arquivo, encoding="ISO-8859-1")
    print("Dataset carregado com sucesso")

    #somente as colunas que serão úteis para RFM
    colunas_uteis = ['Invoice', 'Quantity', 'InvoiceDate', 'Price', 'Customer ID']

    dataset = dataset[colunas_uteis]
    dataset = dataset.dropna(subset=['Customer ID']) #sem identificação do cliente =inutilizável
    dataset = dataset[dataset['Quantity'] > 0] #pessoas que "devolvem" produtos não são clientes
    dataset = dataset[dataset['Price'] > 0] #preço negativo não faz sentido
    
    dataset['Customer ID'] = dataset['Customer ID'].astype(int)
    dataset['InvoiceDate'] = pd.to_datetime(dataset['InvoiceDate'])
    #facilitando o processo de manipulação de datas
    #porem, ja n fiz uma coluna com a recência, pq isso depende de como a gnte vai 
    #fazer isso, eu recomendo fazer a subtração com a data da última venda registrada no dataset

    dataset['TotalPrice'] = dataset['Quantity'] * dataset['Price']
    #ja cria a coluna de preço total para facilitar análises futuras

    return dataset

if __name__ == "__main__": 
    dataset = otimizador('online_retail_II.csv')
    print(dataset.head())
    print(f"{dataset.shape[0]} linhas e {dataset.shape[1]} colunas no dataset final.")
    
    #salvando o dataset otimizado em um novo arquivo 
    dataset.to_csv('online_retail_limpo.csv', index=False)
    print("Arquivo 'online_retail_limpo.csv' salvo com sucesso!")

