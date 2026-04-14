# Raymundo Valentino Solorzano Larios
# Retroalimentacion
# Analisis De Sistemas

peso = input("Cual es tu peso (kg): ")
estatura = input("Ingresa tu estatura en (metros): ")
imc = round(float(peso) / float(estatura) **2,2)
print("Tu índice de masa corporal es " + str(imc))