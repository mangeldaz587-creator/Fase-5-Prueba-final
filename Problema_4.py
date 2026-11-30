Matriz=[ ]         
Nombres = ["Joker", "Klaus", "Obsession", "Backrooms", "Diario de una Pasión", "Ratatouille", "The Truman Show"]    #Lista de nombres
Año_de_lanzamiento=[2019, 2019, 2026, 2026, 2004, 2007, 1998]                                                       #lista de años
Calificacion = [8.3, 8.2, 7.8, 6.7, 7.8, 8.1, 8.2]                                                                  #lista de calificaciones
Genero=["Drama","Aventura","Terror","Terror","Romance","Comedia","Comedia Dramática"]                               #lista de generos

for i in range (7):                                                                     #for i genera una fila por cada caracteristica(4) y 7 pq son 7 datos de cada caracteristica
    Matriz.append([Nombres[i], Año_de_lanzamiento[i], Calificacion[i], Genero[i]])

print("CATÁLOGO DE LA VIDEOTECA")
print(f"{'Título':<25}{'Año':<8}{'Calificación':<15}{'Género':<18}")        #<25, <8, <15, <18  el numero indica el ancho de cada columna
print("-" * 66)                                                      #66 guiones para separar los titulos de la informacion 70 segun la suma del ancho de cada columna 
for fila in Matriz:
    print(f"{fila[0]:<25}{fila[1]:<8}{fila[2]:<15}{fila[3]}")    #fila[0], fila[1], etc. indica cual columna se lee primero: nombres, año, calificacion, genero.
print()

Umbral = float(input ("Ingrese la calificacion de critica de preferencia (1 a 10):"))     # float admite numeros decimales 
while Umbral < 1 or Umbral > 10:                                                          # se repite si se escribe un numero menor a 1 o mayor a 10 
   print("La calificacion debe estar entre 1 y 10.")                                      # mensaje de sugerencia
   Umbral = float(input("Ingrese la calificacion de critica de preferencia (1 a 10):"))   # De nuevo 

Año_limite = int(input("Ingrese el año de lanzamiento (1960 a 2026):"))                   # int solo numeros enteros
while Año_limite < 1960 or Año_limite > 2026:                                             # se repite si se escribe un numero menor a 1960 o mayor a 2026
   print("El año debe estar entre 1960 y 2026.")                                          # mensaje de sugerencia
   Año_limite = int(input("Ingrese el año de lanzamiento (1960 a 2026):"))                # De nuevo 

def contar_pelis(Matriz, Umbral, Año_limite):               # def= funcion llamada para contar pelis usando la matriz, Umbral, Año_limite 
    contador = 0                                            # se establece un contador 
    for fila in Matriz:                                     # para la fila 
        if fila[2] >= Umbral and fila[1] >= Año_limite:     # si los elementos de la fila 2 = calificacion es mayor a la calificacion definida(umbral) definido Y si los elementos de la fila 1 = años es mayor al año limite definido:      
            contador = contador + 1                         # si cumple con esos dos requisitos al contador se le suma una pelicula que cumpla
    return contador                                         #  

total = contar_pelis(Matriz, Umbral, Año_limite)
print("Peliculas que cumplen ambos criterios:", total)

