T = int(input())

for c in range (T):
    PA, PB, G1, G2 = map(float, input().split())
    
    cont = 0
    
    while PA <= PB:
        PA = PA + (PA * G1)//100
        PB = PB + (PB * G2)//100
        
        cont += 1
        
        if cont > 100:
            break
        
    if cont <= 100:
        print(cont, "anos.")
    else:
        print("Mais de 1 seculo.")