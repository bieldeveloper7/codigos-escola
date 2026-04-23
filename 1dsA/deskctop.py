inicio= int(input(" digite o numeero inicial:"))
fim=int(input(" digite o numero final:"))
if inicio>fim:
    inicio,fim=fim,inicio
    soma=0 
    for numero in range(inicio,fim+1):
        soma+=numero 
        print(f" a soma dos numeros de {inicio} ate {fim}e:{soma}")