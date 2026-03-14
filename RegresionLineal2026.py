import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

datos = {
    "salario": [200,250,320,400,431,450,489,530],
    "meses": np.array([2,4,7,9,11,13,15,18]).reshape(-1, 1)
}


modelo = LinearRegression()
modelo.fit(datos['meses'],datos['salario'])

meses_a_predecir = np.array([20,22,24,25,28,
30,32,35]).reshape(-1,1)

salario_predicho = modelo.predict(meses_a_predecir)

print(f"Coeficiente (pendiente): {modelo.coef_[0]:.2f}")
print(f"Intercepto: {modelo.intercept_:.2f}")
print(f"Ecuación: Salario = {modelo.coef_[0]:.2f} * meses + {modelo.intercept_:.2f}")

plt.figure(figsize=(10, 6))


plt.scatter(datos['meses'], datos['salario'], color='blue', s=100, label='Datos reales', zorder=5)

plt.plot(meses_a_predecir, salario_predicho, color='red', linewidth=2, label='Línea de regresión', zorder=4)

plt.title('Relación entre meses de trabajo y salario', 
fontsize=14, fontweight='bold')
plt.xlabel('Meses', fontsize=12)
plt.ylabel('Salario', fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=11)
plt.show()

mesIngresado = int(input("Ingresa el mes a predecir: "))
y = (modelo.coef_[0]*mesIngresado)+modelo.intercept_
print("La prediccion de tu salario para el mes ",mesIngresado," es ",y)