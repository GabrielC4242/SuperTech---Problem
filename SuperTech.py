
tipo_de_cambio_USD_to_MEX = 23.70
tipo_de_cambio_EUR_to_MEX =20.75





# 1- Solicitar al usuario el tipo de conversion EUR to MEX / USD to MEX
#Mostrar mensaje: "Por favor indique el tipo de cambio que quiere utilizar USD o EUR: "


tipo_conversion = input("Ingrese si desea convertir USD o EUR: ")

#2- Solicitar al usuario el monto a convertir
#Mostrar mensaje: "Por favor indique el monto_a_convertir de moneda que quiera converti: "


monto_convertir = float(input("Por favor ingrese el monto a convertir: "))



#3- Realizar la conversion segun el tipo de cambio del momento

if tipo_conversion.upper() == "EUR":
    resultado = monto_convertir * tipo_de_cambio_EUR_to_MEX
    print("El resultado de la conversion de EUR to MEX es: " ,resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_convertir * tipo_de_cambio_USD_to_MEX
    print("El resultado de la conversion de USD to MEX es: " , resultado)
else: print("Tipo de conversion no disponible papu")

    #Si tipo_de_cambio_EUR_to_MEX == EUR
    #    Calcular resultado = tipo_de_cambio_EUR_to_MEX * monto_a_convertir
    #Mostrar: "El resultado de la conversion de EUR to MEX es: ", resultado"
    #Sino si tipo_de_cambio_USD_to_MEX == USD
    #    Calcular resultado = tipo_de_cambio_USD_to_MEX * monto_a_convertir
    #Mostrar: "El resultado de la conversion de USD to MEX es: ", resultado" 
    #Sino: Mostrar: "Tipo de conversion no disponible" 





