# hesap_sahip = "Ali"
# hesap1_bakiye = 1000

# hesap2_sahip = "Ayşe"
# hesap2_bakiye = 500

# def para_yatır(bakiye,miktar):
#     return bakiye + miktar

# def para_çek(bakiye,miktar):
#     if miktar > bakiye:
#         print("yetersiz bakiye")
#         return bakiye
#     return bakiye - miktar

# hesap1_bakiye = para_yatır(hesap1_bakiye,200)
# hesap2_bakiye = para_çek(hesap2_bakiye,100)

# class BankaHesabı:
#     def __init__(self,sahip,bakiye=0):
#        self.sahip = sahip 
#        self.bakiye = bakiye 

#     def para_yatır(self,miktar):
#         self.bakiye += miktar 

#     def para_çek(self,miktar):
#         if miktar > self.bakiye:
#             print("Yetersiz bakiye")
#         else:
#             self.bakiye -= miktar

# ali = BankaHesabı("Ali",1000)
# ayşe = BankaHesabı("Ayşe",500)

# ali.para_yatır(200)
# ayşe.para_çek(100)
# print(ali.bakiye)


# class Öğrenci:
#     def __init__(self,ad,soyad,notlar):
#         self.ad = ad
#         self.soyad = soyad 
#         self.notlar = notlar 

#     def ortalama(self):
#         return sum(self.notlar) / len(self.notlar)

# ali = Öğrenci("Ali","Yılmaz",[80,90,70])
# ayşe = Öğrenci("Ayşe","Demir",[95,85])

# print(ali.ad,ali.soyad,ali.ortalama())
# print(ayşe.ad,ayşe.soyad,ayşe.ortalama())




# class Kitap:
#     def __init__(self,ad,yazar,sayfa):
#         self.ad = ad
#         self.yazar = yazar
#         self.sayfa = sayfa

#     def kitap_bilgisi(self):
#         return self.ad, self.yazar, self.sayfa

#     def uzun_mu(self):
#         return self.sayfa > 200


# kitap1 = Kitap("Harry Potter","J.K. Rowling",350)
# kitap2 = Kitap("Kürk Mantolu Madonna","Sabahattin Ali",160)

# print(kitap1.kitap_bilgisi())
# print(kitap1.uzun_mu())

# print(kitap2.kitap_bilgisi())
# print(kitap2.uzun_mu())


# product = ("P-101","Notebook",75.0)

# code,name,price = product 

# print(f"{code}: {name},{price:.2f} TRY")


# ÖĞRENCİ = ("Ali",22,"MIS")
# isim,yaş,bölüm = ÖĞRENCİ

# print(f"İsim: {isim},Yaş:{yaş},Bölüm:{bölüm}")

# my_savings = (1000,500,310,4000,5000,670,888)

# sorted_savings = sorted(my_savings)
# print(sorted_savings)

# max_saving = max(my_savings)
# print(max_saving)

# min_saving = min(my_savings)
# print(min_saving)

# print(my_savings.count(500))
# print(my_savings.index(4000))

# new_my_savings = my_savings.sort()


# sales = [120.0,95.5,180.0,75.0]

# total = 0.0
# print(len(sales))

# for amount in sales:
#     total += amount

# print(f"Total: {total:.2f} TRY")
# print(f"Average: {total / len(sales):.2f} TRY ")

# sum(sales)
# max(sales)
# min(sales)
# len(sales)

# customer_ids = ["C01","C02","C01","C03","C02"]
# unique_customers = set(customer_ids)

# print("Visits:",len(customer_ids))
# print("Unique customers:",len(unique_customers))

# approved_codes = ("P-101","P-102","P-103")
# code = input("Product code:").strip().upper()

# if code in approved_codes:
#     print("Known product")
# else:
#     print("Unknown product")

# sales = [120,500,75,820,300]
# large_sales = []

# for sale in sales:
#     if sale >= 500:
#         large_sales.append(sale)
# print("Large sales:",large_sales)