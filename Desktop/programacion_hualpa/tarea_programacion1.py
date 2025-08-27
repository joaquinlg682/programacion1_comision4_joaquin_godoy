#tarea de joaquin godoy promocion 4

print("EJERCICIO 6")

parcial1=float(input("ingrese la nota del primer pacrial: "))
parcial2=float(input("ingrese la nota del segundo parcial: "))
parcial3=float(input("ingrese la nota del tercer parcial: "))

suma_total=parcial1+parcial2+parcial3

promedio=suma_total/3

Mult=0.55
promedio=promedio*0.55

examen=float(input("ingrese la nota del examen final: "))
nota_examen=examen*0.30

trabajo_practico=float(input("ingrese la nota del trabajo practico: "))
nota_trabajo=trabajo_practico*0.15

nota_final=promedio+nota_examen+nota_trabajo

print(f"el total seria: {nota_final}")


print("EJERCICIO 7: ")

dolares=float(input("ingrese el monto en dolares: "))

pesos_col=4029*dolares
pesos_arg=1351*dolares
euros=0.86*dolares

print(f"el dinero transformado a pesos colombianos: {pesos_col}")
print(f"el dinero transformado en pesos argentinos: {pesos_arg}")
print(f"el dinero transformado en euros seria: {euros}")


print("EJERCICIO 8")

km=float(input("ingrese la distancia de los kilometros: "))
gasolina=float(input("ingrese el precio de la gasolina: "))

litros= (km/100)*8
costo=litros*gasolina
tiempo=km*90

print(f"los litros que necesitan son: {litros}")
print(f"el costo total del viaje es: {costo}")
print(f"el tiempo estimado serian de: {tiempo}")


print("EJERCICIO 9")

monto_soli=float(input("ingrese el monto solicitado: "))

interes=monto_soli*0.02
monto_total=monto_soli*(1+0.02*12)
cuota_mensual=monto_total/12

print(f"el total a devolver es: {monto_total}")
print(f"la cuota mensual es de: {cuota_mensual}")