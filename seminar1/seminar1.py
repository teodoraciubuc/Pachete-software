x = 6
y = 5
z= x + y
print(z)
print(type(x))

a= True
b= int('3')
print(b)
print(type(a))
print(type(b))

a ='seminar pachete software'
a2 ='       seminar pachete software'
print(a[2])
print(a[2:10])
print(a2.strip())
print(len(a))

lista = ['laptop', 'scaun', 'tabla']
print(lista[0])
lista[1]= 'calculator'
print(lista)
print(len(lista))

tuplu = ('carte', 'seminar', 'creion')
# tuplu[1] = 'calculator'
print(tuplu)

set = {'carte', 'seminar', 'creion'}
print(set)

dictionar = {'laptop': 'ASUS', 'facultate': 'ASE', 'tabla': 'ABC'}
print(dictionar.get('laptop'))


x = 100
if x< 0:
    print('nr negativ')
elif x == 0:
    print('nr nul')
else:
    print('x pozitiv')