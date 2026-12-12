# recommendation_system.py
# Sistema de recomendación simple de productos usando K vecinos más cercanos (KNN).
# Código inicial generado con apoyo de GitHub Copilot y luego revisado y comentado.
#
# Columnas del dataset (products.csv):
#   feature1 = precio (escala 1 a 10)
#   feature2 = valoración de los clientes (escala 1 a 10)
#   feature3 = popularidad / ventas (escala 1 a 10)
#   label    = categoría del producto (Tecnologia, Hogar, Deportes)

# Importar las librerías necesarias
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.neighbors import KNeighborsClassifier, NearestNeighbors

# Cargar los datos (dataset de productos incluido en el repositorio)
data = pd.read_csv("products.csv")

# Preprocesamiento de datos
# Seleccionar las características (X) y la etiqueta (y)
features = data[["feature1", "feature2", "feature3"]]
labels = data["label"]

# Dividir los datos en conjuntos de entrenamiento (80 %) y prueba (20 %)
X_train, X_test, y_train, y_test = train_test_split(
    features, labels, test_size=0.2, random_state=42
)

# Crear y entrenar el modelo de clasificación
model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train, y_train)

# Realizar predicciones con los datos de prueba
y_pred = model.predict(X_test)

# Evaluar el modelo
accuracy = accuracy_score(y_test, y_pred)
print(f"Accuracy: {accuracy * 100:.2f}%")


# Función de recomendación: predice la categoría de un producto nuevo
def recommend(product_features):
    # Se usa un DataFrame con los mismos nombres de columnas del entrenamiento
    entrada = pd.DataFrame([product_features], columns=["feature1", "feature2", "feature3"])
    prediction = model.predict(entrada)
    return prediction[0]


# Función extra: busca los productos más parecidos dentro del catálogo
buscador = NearestNeighbors(n_neighbors=3)
buscador.fit(features)


def similar_products(product_features, cantidad=3):
    entrada = pd.DataFrame([product_features], columns=["feature1", "feature2", "feature3"])
    distancias, indices = buscador.kneighbors(entrada, n_neighbors=cantidad)
    # Devuelve los nombres de los productos más cercanos
    return data.iloc[indices[0]]["nombre"].tolist()


# Ejemplo de uso de la función de recomendación
if __name__ == "__main__":
    example_product = [8.0, 7.0, 6.0]  # precio alto, buena valoración, popularidad media
    recommended_product = recommend(example_product)
    print(f"Recommended Product (categoria): {recommended_product}")
    print(f"Productos similares: {', '.join(similar_products(example_product))}")
