
import pandas as pd
import matplotlib.pyplot as plt

peliculas = pd.read_csv("peliculas.csv")

df = peliculas[["titulo", "genero", "calificacion", "anio"]].copy()

df["clasica"] = df["anio"] < 1995

def clasificar(nota):
    if nota > 8.5:
        return "Excelente"
    elif nota >= 7.0:
        return "Buena"
    elif nota >= 5.0:
        return "Regular"
    elif nota >= 3.0:
        return "Mala"
    else:
        return "Pésima"

df["Apreciacion"] = df["calificacion"].apply(clasificar)

df.to_csv("peliculas_procesadas.csv", index=False)

promedios = df.groupby("genero")["calificacion"].mean()

promedios.plot(kind="bar")
plt.title("Promedio de calificación por género")
plt.xlabel("Género")
plt.ylabel("Calificación promedio")
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.close()

cantidades = df.groupby("genero").size()

cantidades.plot(kind="bar")
plt.title("Cantidad de películas por género")
plt.xlabel("Género")
plt.ylabel("Cantidad de películas")
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.close()

print("¡Análisis terminado!")
print(df.head())
