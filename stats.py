# utilidades internas

def limpiar(lista):
    '''
    Elimina valores NaN de una lista numérica.
    
    Parameters
    ----------
    lista: list 
     Lista de valores numéricos.

    Returns
    ------
    list
     Nueva lista sin valores NaN.
    '''
    limpia=[]
    for x in lista:
        if x==x: #True si no es NaN
            limpia.append(x)
    return limpia

# medidas de tendencia central

def media(lista):
    '''
    Calcula la media aritmética de una lista de números.
    Ignora valores NaN.
    
    Parameters
    ----------
    lista: list
     Lista de valores numéricos.

    Returns
    -------
    float o None
     Media de la lista numérica o None si no es posible calcularla.
    '''
    datos=limpiar(lista)
    if len(datos)==0:
        return None
    return sum(datos)/len(datos)

def mediana(lista):
    '''
    Calcula la mediana de una lista de números.
    Ignora valores NaN.

    Parameters
    ----------
    lista: list
     Lista de valores numéricos

    Returns
    -------
    float o None
     Mediana de la lista numérica o None si no es posible calcularla.
    '''
    datos=sorted(limpiar(lista))
    n=len(datos)
    if n==0:
        return None
    mitad=n//2
    if n%2==0:
        return float((datos[mitad-1]+datos[mitad])/2)
    return float(datos[mitad])
    
def moda(lista):
    '''
    Calcula la moda de una lista de números.
    Puede retornar más de un valor.
    Ignora valores NaN.  
    
    Parameters
    ----------
    lista: list
     Lista de valores numéricos.

    Returns
    -------
    list o float o None
     Moda de la lista numérica o None si no es posible calcularla.
    '''
    datos=limpiar(lista)
    if len(datos)==0:
        return None
    frecuencias={}
    for x in datos:
        frecuencias[x]=frecuencias.get(x,0)+1
    freq_max=max(frecuencias.values())
    if freq_max==1:
        return None
    modas=[k for k,v in frecuencias.items() if v==freq_max]
    return modas if len(modas)>1 else float(modas[0])

# medidas de dispersión

def rango(lista):
    '''
    Calcula el rango de una lista de números.
    Ignora valores NaN.
    
    Parameters
    ----------
    lista: list
     Lista de valores numéricos.
    
    Returns
    -------
    float o None
     Rango de la lista numérica o None si no es posible calcularlo.
    '''
    datos=limpiar(lista)
    if len(datos)==0:
        return None
    return float(max(datos)-min(datos))

def MAD(lista):
    '''
    Calcula la desviación mediana absoluta de una lista de números.
    Ignora valores NaN.

    Parameters
    ----------
    lista: list
     Lista de valores numéricos.

    Returns
    -------
    float o None
     Desviación mediana absoluta de la lista numérica o None si no es posible calcularla.
    '''
    datos=limpiar(lista)
    if len(datos)==0:
        return None
    med=media(datos)
    desviaciones=[abs(x-med) for x in datos]
    return mediana(desviaciones)

def varianza(lista):
    '''
    Calcula la varianza de una lista de números.
    Ignora valores NaN.  
    
    Parameters
    ----------
    lista: list
     Lista de valores numéricos.

    Returns
    -------
    float o None
     Varianza de la lista numérica o None si no es posible calcularla.
    '''
    datos=limpiar(lista)
    n=len(datos)
    if n==0:
        return None
    m=media(datos)
    suma=0
    for x in datos:
        suma+=(x-m)**2
    return float(suma/n)

def desviacion_estandar(lista):
    '''
    Calcula la desviación estándar de una lista de números.
    Ignora valores NaN.
    
    Parameters
    ----------
    lista: list
     Lista de valores numéricos.
    
    Returns
    -------
    float o None
     Desviación estándar de la lista numérica o None si no es posible calcularla.
    '''
    v=varianza(lista)
    if v is None:
        return None
    return float(v**0.5)

# percentiles e IQR 

def percentil(lista,p):
    '''
    Calcula el percentil p de una lista de números.
    Se utiliza interpolación lineal cuando la posición calculada no es un entero.
    Ignora valores NaN.

    Parameters
    ----------
    lista: list
     Lista de valores numéricos
    p: float o int
     Percentil a calcular. Debe estar en el rango [0,100].

    Returns
    -------
    float o None
     Percentil p de la lista numérica o None si no es posible calcularlo.
    '''
    datos=sorted(limpiar(lista))
    n=len(datos)
    if n==0 or not (0<=p<=100):
        return None
    k=(n-1)*p/100
    f=int(k)
    c=min(f+1,n-1)
    if f==c:
        return float(datos[f])
    return float(datos[f]+(k-f)*(datos[c]-datos[f]))

def rango_intercuartil(lista):
    '''
    Calcula el rango intercuartil de una lista de números.
    Ignora valores NaN.

    Parameters
    ----------
    lista: list
     Lista de valores numéricos.

    Returns
    -------
    float o None
     Rango intercuartil de la lista numérica o None si no es posible calcularlo.
    '''
    q1=percentil(lista,25)
    q3=percentil(lista,75)
    if q1 is None or q3 is None:
        return None
    return float(q3-q1)

# covarianza y correlación

def covarianza(x,y):
    '''
    Calcula la covarianza entre dos listas de números.
    Ignora valores NaN.

    Parameters
    ----------
    x: list
     Lista de valores numéricos de la primera variable.
    y: list
     Lista de valores numéricos de la segunda variable.

    Returns
    -------
    float o None
     Covarianza entre las listas numéricas o None si no es posible calcularla.
    '''
    x=limpiar(x)
    y=limpiar(y)
    if len(x) != len(y) or len(x)==0:
        return None
    mx=media(x)
    my=media(y)
    suma=0
    for i in range(len(x)):
        suma+=(x[i]-mx)+(y[i]-my)
    return float(suma/len(x))

def correlación(x,y):
    '''
    Calcula el coeficiente de correlación entre dos listas de números.
    Toma valores entre -1 y 1.
    Ignora valores NaN.

    Parameters
    ----------
    x: list
     Lista de valores numéricos de la primera variable.
    y: list
     Lista de valores numéricos de la segunda variable.

    Returns
    -------
    float o None
     Coeficiente de correlación entre las listas numéricas o None si no es posible calcularlo.
    '''
    cov=covarianza(x,y)
    if cov is None:
        return None
    dx=desviacion_estandar(x)
    dy=desviacion_estandar(y)
    if dx==0 or dy==0:
        return None
    return float(cov/(dx*dy))