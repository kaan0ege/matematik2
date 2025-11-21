import matematik,math,colorama
from colorama import Fore

a=int(input("sayı gir bebiş"))
matematik.faktoriyel(a)

b=int(input("taban gir bebiş"))
c=int(input("yükseklik gir bebiş"))
matematik.ucgendealan(b,c)

print(Fore.CYAN,math.cos(60))

d=int(input("taban gir bebiş"))
e=int(input("üstaban gir bebiş"))
f=int(input("yükseklik gir bebiş"))

matematik.yamukalan(d,e,f)

akenar=int(input("akenar gir bebiş"))
bkenar=(input("bkenar gir bebiş"))
ckenar=int(input("ckenar gir bebiş"))

matematik.heron(akenar,bkenar,ckenar)

