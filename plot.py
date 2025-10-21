import numpy as np  #Импортируем библиотеки
import matplotlib.pyplot as plt  #Импортируем библиотеки

x = np.linspace(21,32,133)  #Задаем область определения функции
y = x**5 + x**4 + 4  #Задаем фунцию
plt.plot(x, y)  #Создание графика
plt.show()  #График функции