# Importamos las librerías necesarias
from sklearn.tree import DecisionTreeClassifier

# Datos de entrenamiento: [peso (gramos), textura (0 = rugosa, 1 = suave)]
X = [
    [150, 0],  # Naranja
    [130, 0],  # Naranja
    [180, 1],  # Manzana
    [160, 1],  # Manzana
]

# Etiquetas de las frutas (0 = Naranja, 1 = Manzana)
y = [0, 0, 1, 1]

# Crear y entrenar el modelo de árbol de decisión
modelo = DecisionTreeClassifier()
modelo.fit(X, y)

# Nuevas frutas para clasificar
nuevas_frutas = [
    [155, 1],  # Se parece más a una Manzana
    [140, 0],  # Se parece más a una Naranja
]

# Realizar predicciones
predicciones = modelo.predict(nuevas_frutas)

# Mostrar los resultados
for fruta, prediccion in zip(nuevas_frutas, predicciones):
    categoria = "Manzana" if prediccion == 1 else "Naranja"
    print(f"Peso: {fruta[0]}g, Textura: {'Suave' if fruta[1] == 1 else 'Rugosa'} → Clasificación: {categoria}")
