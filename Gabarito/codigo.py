import pyautogui 
import time

link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

pyautogui.PAUSE = 0.5

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write(link)
pyautogui.press("enter")
time.sleep(2) #pyautogui hashtag

pyautogui.click(x=705, y=408)
pyautogui.write("estevaopardalribeiro@gmail.com")
pyautogui.press("tab")
pyautogui.write("senha dificil")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)

import pandas
tabela = pandas.read_csv("produtos.csv")

for linha in tabela.index:
    pyautogui.click(x=728, y=293)
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")

    preco_unitario = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco_unitario)
    pyautogui.press("tab")

    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if obs != "nan":
        pyautogui.write(str(obs))
        pyautogui.press("tab")
    pyautogui.press("enter")
    pyautogui.scroll(5000)

