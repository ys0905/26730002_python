환율={"달러":1167,"엔":1.096,"유로":1268,"위안":171}
a=input("입력: ")
num,currency=a.split()
print(float(num)*환율[currency],"원")
