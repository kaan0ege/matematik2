
def faktoriyel(sayi1):
    sonuc = 1
    for i in range(1,sayi1+1):
        sonuc*=i
    print(sonuc)

def ucgendealan(taban,yukseklik):
    sonuc=(taban*yukseklik)/2
    print(sonuc)

def yamukalan(taban,ustaban,yukseklik):
    sonuc=(taban+ustaban)*yukseklik/2
    print(sonuc)

def heron(akenar,bkenar,ckenar):
    u=(akenar+bkenar+ckenar)/2
    alankare=u*(u-akenar)*(u-bkenar)*(u-ckenar)
    alan=alankare**0.5
    print(alan)

