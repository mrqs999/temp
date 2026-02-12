print ("Convertendo de Celcius para Fahrenheit e vice-versa.")
celsius = float(input("Digite os graus em celcius: "))
fahrenheit = 9/5 * celsius + 32
print(f"{celsius}°C é igual a {fahrenheit:.2f}°F")
fahrenheit = float(input("Digite a temperatura em Fahrenheit: "))
celsius = (fahrenheit - 32) / 1.8
print(f"{fahrenheit}°F é igual a {celsius:.2f}°C")