#Variables con los criterios de filtro (umbrales)
umbral_calificacion= 8.5 
#Calificacion minima (1 a 10)
año_limite= 2020
#Matriz del catalogo de la videoteca 
Catalogo= [
    ["Rapidos y furiosos",2009,8.7,"acción"],
    ["La monja",2018,8.9,"terror"],
    ["spider man 2",2004,8.3,"acción"],
    ["La morgue",2016,9.0,"terror"],
    ["John wick:Capitulo 2",2017,8.6,"acción"],
    ["Deadpool 2",2018,8.0,"acción"],
    ["Nobody 2",2025,9.1,"acción"]
]
# Función modular para contar los títulos destacados.
def contar_titulos_destacados(matriz, umbral_calificacion, año_limite):
    contador = 0
    for pelicula in matriz:
        titulo= pelicula[0]
        año = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= umbral_calificacion and año >= año_limite:
            contador += 1
            print(titulo)
    return contador

# Salida del resultado
total=contar_titulos_destacados(Catalogo,umbral_calificacion,año_limite)
print("El numero total de películas que cumplen con el criterio es:",total)
