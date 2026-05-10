def karakter_tipi_belirle(karakter):

    if karakter.isdigit():
        return 'RAKAM'
    elif karakter.isalpha() and karakter.isupper():
        return 'BUYUK_HARF'
    elif karakter == '_':
        return 'BOSLUK'
    else:
        return 'GECERSIZ'

def turing_makinesi_sozluk_modeli():
    gecis_tablosu = {
        ('q0', 'RAKAM'): 'q1',
        ('q1', 'RAKAM'): 'q2',
        ('q2', 'BUYUK_HARF'): 'q3',
        ('q3', 'BUYUK_HARF'): 'q4',
        ('q4', 'RAKAM'): 'q5',
        ('q5', 'RAKAM'): 'q6',
        ('q6', 'RAKAM'): 'q7',
        ('q7', 'BOSLUK'): 'q_kabul'
    }

    plaka = input("\nLütfen bir plaka giriniz: ")
    
    bant = list(plaka) + ['_']
    kafa = 0
    durum = 'q0'
    
    
    while durum not in ['q_kabul', 'q_red']:
        if kafa >= len(bant):
            okunan = '_'
        else:
            okunan = bant[kafa]
            
        bant_str = "".join(bant)
        
        print(f"\nDurum: {durum:^3} | Okunan: '{okunan}' | Kafa: R | Bant: {bant_str}")
        
        sembol_tipi = karakter_tipi_belirle(okunan)
        
        durum = gecis_tablosu.get((durum, sembol_tipi), 'q_red')
        
        if durum not in ['q_kabul', 'q_red']:
            kafa += 1

    print("\nSONUÇ:")
    if durum == 'q_kabul':
        print("KABUL")
    else:
        print("RED")

if __name__ == "__main__":
    turing_makinesi_sozluk_modeli()
