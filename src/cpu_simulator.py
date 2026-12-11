# kucuk cpu akümülator simulatoru 
#komutlar: LOAD X, ADD X, SUB , MUL X, HALT

#SAYI ALAN KOMUTLAR "HALT SAYI ALMAZ"

komutlar=["LOAD","ADD","SUB","MUL",]


# bu fonsk. girilen satırın gecerli bir komut olup olmadıgını kontrol edecek
def gecerli_mi(satir):
    ayirma=satir.split()
    if len(ayirma)==1:
        return ayirma[0]=="HALT"
    if len(ayirma)==2 and ayirma[0] in komutlar:
        try:
             int(ayirma[1])
             return True
        except ValueError:
            return False
    return False  


# bu fonks. kullanıcıdan komut alır ve halt gırene kadar hafıza lıstesıne ekler

def komut_al():
    print("komutlari girin btirmek için halt girin")
    hafiza=[]
    while True:
        satir=input("komutu girin: " ).strip().upper() # bosluk ve buuyuk harf ıcın 
        if not gecerli_mi(satir):
            print("hatali komut,tekrar girin")
            continue
        hafiza.append(satir)
        if satir =="HALT":
            break
    return hafiza 



# bu fonks. koutu cozer işlem kodunu ve sayıyı birbirnden ayırır

def coz(ir):
    parcalar=ir.split()
    islem=parcalar[0]
    if len(parcalar)==2:
        deger =int(parcalar[1])
    else :
        deger= None
    return islem,deger



# bu fonks komutu yurutur ve akumulatorun yenı degerını dondurur
def yurut(islem,deger,acc):
    if islem=="LOAD":
        acc=deger
    elif islem =="ADD":
        acc=acc+deger
    elif islem =="SUB":
        acc=acc-deger
    elif islem =="MUL":
        acc=acc*deger
    return acc



# bu fonksıyon makıne dongusunu halt gelene  tekrarlar

def calistir(hafiza):
    pc=0
    Akümülatör=0
    while pc<len(hafiza):
        # getir : pc nin komutunu ır ye al pc yi sonrakı komuta gecır 
        ir=hafiza[pc]
        pc=pc+1
        #çöz
        islem,deger=coz(ir)
        #yurut
        if islem =="HALT":
            print("halt: program durdu sonuc :",Akümülatör)
            break
        Akümülatör=yurut(islem,deger,Akümülatör)
        print(f"IR:{ir} | PC:{pc} | Akümülatör:{Akümülatör}")


#programın baslaması:

if __name__== "__main__":
    program=komut_al()
    calistir(program)



