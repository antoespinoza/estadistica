# Estadística en Python (sin librerías externas)
Este repositorio contiene la implementación de funciones estadísticas básicas utilizando únicamente Python estándar.
---
# Estructura del proyecto
- stats.py -> implementación de funciones estadísticas
- main.py -> pruebas de uso
- README.md -> documentación del proyecto
---
# Funciones
- medidas de tendencia central: media, mediana y moda
- medidas de dispersión: rango, desviación mediana absoluta, varianza y desviación estándar
- medidas de posición: percentil y rango intercuartil
- medidas bivariadas: covarianza y correlación
---
# Tratamineto de NaN
- los valores NaN son ignorados en los cálculos gracias a la función interna 'limpiar'
- en covarianza y correlación: si las listas no tienen la misma longitud antes o después de la limpieza, la función devuelve None
  - esto evita resultados estadísticamente inválidos
