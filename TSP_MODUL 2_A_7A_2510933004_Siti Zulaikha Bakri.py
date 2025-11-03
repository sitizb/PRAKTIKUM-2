print ("NAMA : SITI ZULAIKHA BAKRI")
print ( "NIM : 2510933004")
print ( "KELOMPOK : 7A")
print ( "ASISTEN PEMBIMBING : M. REYVANZ FAIZACKY")

NIM= int(input("4 digitterakhir nim :"))
ABC= int(input ("3 digittearkhir:"))
total_belanja_pelanggan = ABC * 1000
print ("total belanja pelanggan= Rp", ABC , ".000")
D =int(input ("1 digitterakhir:" ))
silver = 1-4
diskon = 5/100
gold = 5-7
diskon= 10/100
platinum = 8-9
diskon= 15/100
non_member = 0 

if  1<=D <=4 :
     diskon=5/100
     membership = "silver"
elif 5<=D <=7 :
    diskon=10/100 
    membership= "gold"
elif 8<=D <=9 :
    diskon = 15/100
    membership = "platinum"
else :
       non_member== 0
       diskon = 0
       membership = "non member"

print ("membership=", membership)
besar_diskon = total_belanja_pelanggan * diskon
print ("besar diskon= Rp", besar_diskon)
total_setelah_diskon = total_belanja_pelanggan- besar_diskon
print ("total setelah diskon= Rp", total_setelah_diskon)

print ("metode pembayaran")
print ("1=Tunai")
print ("2=QRIS")
print ("3=Debit")

pilih= int(input("metode pembayaran"))

if pilih == 1:
     metode_pembayaran= "tunai"
     total_biaya_akhir = total_setelah_diskon
elif pilih == 2 :
    metode_pembayaran ="QRIS"
    total_biaya_akhir = total_setelah_diskon + 2500
elif pilih == 3 :
     metode_pembayaran = "Debit"
     total_biaya_akhir = total_setelah_diskon + 5000
else :
     print ("metode tidak terdeteksi : ")

print ("total biaya akhir adalah= Rp ", total_biaya_akhir)




