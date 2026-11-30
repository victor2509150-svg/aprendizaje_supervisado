# Nuestro API será muy sencillo, pero poderoso. Crea un archivo app.py vacío y comencemos.
# Importamos los paquetes
#from flask import Flask, jsonify, request
#import pickle
#import numpy as np
# Usaremos Flask para crear y exponer endpoints, numpy para alimentar los datos al modelo y pickle
# para cargar el modelo en nuestra API.


# Cargamos el modelo
# En el notebook pasado guardamos el modelo usando Pickle.
# Ahora haremos el proceso inverso:
# leeremos el archivo que guardamos.
#modelo = None #Le decimos que modelo es None para que no nos de error al correr el código.

# Cargamos el modelo
#with open("modelo.pkl", "rb") as file:
#    modelo = pickle.load(file)

# Después creamos el app de Flask
# Esto es algo que seguramente has hecho anteriormente. Crearemos una app de flask con un sólo 
# endpoint "/predict" el cual será accesible a travésde un POST. Los datos de entrada se enviarán en
# formato JSON.
#app = Flask(__name__)

#@app.route('/predecir', methods=['POST'])
#def predict():
    # Obtener el json
#    data = request.get_json(force=True)

    # Convertir los datos a un array de numpy
#    imput_data = np.array(data['input']).reshape(1, -1)

    # Hacer la predicción
#    prediccion = modelo.predict(input_data)

    # regresar predicción en formato json
 #   return jsonify({'prediccion': int(prediccion[0])})

#if __name__ == '__main__':
#    app.run(debug=True)


    # TODO JUNTO
    # Nuestro archivo debería verse así

from flask import Flask, request, jsonify
import pickle
import numpy as np

modelo = None

# Cargar el modelo
with open("modelo.pkl", 'rb') as file:
    modelo = pickle.load(file)

app = Flask(__name__)

@app.route('/predecir', methods=['POST'])
def predict():
    # obtener json
    data = request.get_json(force=True)
    
    # convertir los datos a un arreglo de Numpy
    input_data = np.array(data['input']).reshape(1, -1)
    
    # Hacer predicción
    prediccion = modelo.predict(input_data)
    
    # regresar predicción en formato json
    return jsonify({'prediccion': int(prediccion[0])})

if __name__ == '__main__':
    app.run(debug=True)