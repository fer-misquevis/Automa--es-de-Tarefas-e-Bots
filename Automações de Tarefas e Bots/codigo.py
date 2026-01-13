# Passo a passo do seu programa
# Passo 1: Entrar no sistema da empresa
# Passo 2: Fazer login com usuário e senha
# Passo 3: Abrir a base de dados
# Passo 4: Cadastrar um produto
# Passo 5: Repetir o passo 4 até acabas a lista de produtos 

from numpy import nan
import pyautogui
import time

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta um atalho

pyautogui.PAUSE = 1  # tempo de espera entre cada comando
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Passo 1: Entrar no sistema da empresa
# Abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Passo 2: Fazer login com usuário e senha
pyautogui.write(link)
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(5)
# clicar no campo de e-mail
pyautogui.click(x=470, y=377)
pyautogui.write("fmisquevis@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha1234")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(4)

# Passo 3: Abrir a base de dados (importar o arquivo)
# pip install pandas openpyxl   

import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

for linha in tabela.index: #index = linhas/indices da tabela (se fosse tabela.columns seria as colunas)
    # Passo 4: Cadastrar um produto
    pyautogui.click(x=492, y=255) # clicar no campo do codigo do produto
    #codigo
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")
    # marca
    marca = tabela.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")
    #tipo
    tipo = tabela.loc[linha, "tipo"]  
    pyautogui.write(tipo)
    pyautogui.press("tab")
    #categoria
    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")
    #preço
    preco = tabela.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco))
    pyautogui.press("tab")
    #custo
    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")
    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") #passar para o botao enviar

    pyautogui.press("enter")  # salvar o produto
    #voltar pro inicio da tela
    pyautogui.scroll(5000)
    5.000   
    



