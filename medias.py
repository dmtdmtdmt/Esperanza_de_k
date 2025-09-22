from math import sqrt
from decimal import Decimal, getcontext
from datetime import datetime
import subprocess
getcontext().prec = 10000
i = j = k = 0
y = MEMx = mem = pr = suma = suma1 = p = 0
minimo = 1500
lista = []
lista3 = []
hora = datetime.now()
a = f"{hora.strftime('Data_%A_%d-%m-%Y_%H:%M:%S-%p')}" 
def mostrar_progreso(actual, total, ancho=50):
    porcentaje = actual / total
    barras_completas = int(ancho * porcentaje)
    barra = "." * barras_completas + " " * (ancho - barras_completas)
    print(f"\r[{barra}] {actual}/{total} ({porcentaje:.1%})", end="", 
    flush=True)
print("This program guarantees "+str(minimo)+" terms in any sequence...")
x = 2**60
MEMx = MEMxx = x
if x == 1:
    i = 2
    j = 1
Rep=10**(4)
imprim=input('Save raw data (y)/Do not save (ENTER):')
print("\n")
while k < Rep + 1:
    k += 1
    if x == 1:
        x = 4
    while (x != 1) or (p < minimo):
        p += 1
        if x % 2 == 0:
            x = x // 2
            i = i + 1
        else:
            x = 3 * x + 1
            j = j + 1
    if imprim == 'Y' or imprim == 'y':
        with open(a + '.txt', 'a') as archivo:
            archivo.write(str(i / j)+"\n")
    mem = i/j
    lista.append(mem)
    pr = pr + mem
    i = j = p = 0
    x = MEMx + 1
    MEMx = x
    mostrar_progreso(k, Rep + 1)
for y in lista:
    suma = suma + (pr/Rep - y)**2
for y in lista3:
    suma1 = suma1 + y
print('\n\nInterval:\t['+str(MEMxx)+","+str(MEMxx + Rep - 1)+"]")
print('Analyzed:\t', Rep)
print('***********************************')
print('E(k) Minimum:\t', min(lista))
print('E(k) Maximum:\t', max(lista))
print('E(E(k)):\t', pr/Rep)
if Rep > 1:
    print('s(E(k)):\t', sqrt(suma/Rep))
else:
    print('s(E(k)):\t 0')
with open(a + '.txt', 'a') as archivo:
    archivo.write('\n\nInterval:['+str(MEMxx)+","+str(MEMxx + Rep - 1)+"]\n")
    archivo.write('Analyzed:'+ str(Rep)+"\n")
    archivo.write('***********************************\n')
    archivo.write('E(k) Minimum:'+str(min(lista))+"\n")
    archivo.write('E(k) Maximum:'+str(max(lista))+"\n")
    archivo.write('E(E(k)):    '+str(pr/Rep)+"\n")
    if Rep > 1:
        archivo.write('s(E(k)):    '+str(sqrt(suma/Rep))+"\n")
    else:
        archivo.write('s(E(k)):     0\n')
print('\nResults saved in ---'+ a + '.txt---', )
subprocess.call(["open",a + '.txt'])
