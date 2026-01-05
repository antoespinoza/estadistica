from stats import media, mediana, moda, rango, MAD, varianza, desviacion_estandar, percentil, rango_intercuartil, covarianza, correlación
ej1 = [1,2,8,4,float('nan'),6,6,7,8,9,10]
ej2 = []
print('Media:', media(ej1))
print('Mediana:', mediana(ej1))
print('Moda:', moda(ej1))
print('Rango:', rango(ej1))
print('Desviación mediana absoluta:', MAD(ej1))
print('Varianza:', varianza(ej1))
print('Desviación estándar:', desviacion_estandar(ej1))
print('Percentil (Q3):', percentil(ej1,75))
print('Rango intercuartil:', rango_intercuartil(ej1))
print('Covarianza:', covarianza(ej1,ej2))
print('correlación:', correlación(ej1,ej2))