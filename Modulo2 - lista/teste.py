teste = []
galera= []

for i in range(2):
    teste.append('Nome'+str(i))
    teste.append(20+i)
    galera.append(teste[:])
    teste.clear()
print(galera)