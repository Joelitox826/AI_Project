# AI_Project – Sistema de recomendación con GitHub Copilot

**Asignatura:** Electivo de Tendencias del Sector Productivo y de Servicios
**Actividad:** Actividad formativa – GitHub Copilot (Unidad 3, Semana 8)
**Estudiante:** [Tu nombre completo]
**Sección:** [Tu sección]

## Descripción

En este proyecto se usó GitHub Copilot dentro de Visual Studio Code para crear un sistema de recomendación simple de productos en Python. El modelo usa el algoritmo K vecinos más cercanos (KNN) de la librería scikit-learn para predecir la categoría de un producto según tres características (precio, valoración y popularidad) y también muestra los productos más parecidos del catálogo.

## Archivos del repositorio

| Archivo | Descripción |
|---|---|
| `recommendation_system.py` | Código del sistema de recomendación |
| `products.csv` | Dataset de ejemplo con 30 productos |
| `requirements.txt` | Librerías necesarias |
| `README.md` | Documentación del proceso |

## Proceso realizado

### 1. Creación de la cuenta en GitHub y activación de Copilot
Ingresé a https://github.com, creé mi cuenta, validé el correo y luego activé GitHub Copilot en el plan gratuito (Copilot Free) desde la sección de precios.

![Cuenta y Copilot](capturas/01_cuenta_copilot.png)

### 2. Creación del repositorio
Desde el botón **New** creé el repositorio `AI_Project`, lo dejé público y agregué un archivo README, un `.gitignore` de Python y una licencia MIT.

![Repositorio creado](capturas/02_repositorio.png)

### 3. Clonación del repositorio en Visual Studio Code
Abrí Visual Studio Code y en la terminal integrada ejecuté:

```bash
git clone https://github.com/Joelitox826/AI_Project.git
cd AI_Project
```

![Clonación](capturas/03_clonar.png)

### 4. Creación del código con GitHub Copilot
Creé el archivo `recommendation_system.py` y escribí comentarios describiendo lo que necesitaba (importar librerías, cargar datos, dividir el dataset, entrenar el modelo, etc.). Copilot fue sugiriendo el código línea a línea y yo aceptaba las sugerencias con la tecla **Tab**. Después revisé el código, corregí detalles y agregué una función para mostrar productos similares.

![Copilot sugiriendo código](capturas/04_copilot.png)

### 5. Ejecución del programa
Instalé las librerías y ejecuté el programa:

```bash
pip install -r requirements.txt
python recommendation_system.py
```

Resultado obtenido:

```
Accuracy: 100.00%
Recommended Product (categoria): Tecnologia
Productos similares: Monitor, Audifonos, Tablet
```

![Ejecución](capturas/05_ejecucion.png)

### 6. Commit y push a GitHub
Subí los cambios con los siguientes comandos:

```bash
git add .
git commit -m "Add recommendation system example"
git push -u origin main
```

![Push](capturas/06_push.png)

## Conclusión

GitHub Copilot ayudó a escribir el código más rápido, sobre todo en la parte de importar librerías y armar la estructura del modelo. Igual fue necesario revisar lo que sugería, porque no siempre entiende el contexto completo (por ejemplo, el nombre del archivo de datos o el formato de entrada de la función). Me quedó claro que es una herramienta de apoyo y que la responsabilidad de entender y validar el código sigue siendo del programador.
