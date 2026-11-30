#proyecto tienda de música-vinilos
print("bienvenido a la tienda de vinilos karpe diem")
#Diccionarios
# RF-01: Catalogo inicial con 4 vinilos en diccionarios dentro de una lista
cont=0
vinilo1={
    "album":"fine line",
    "artista":"Harry styles ",
    "precio ":750,
    "codigo":101,
    "stock": 5
}
vinilo2={
    "álbum":"thriller",
    "artista":"Michael Jackson ",
    "precio ":700,
    "codigo":405,
    "stock":4
}
vinilo3={
    "album":"24kmagic",
    "artista ": "Bruno mars ",
    "precio " :700,
    "codigo":302,
    "stock":4
}
vinilo4={
    "album ":" A night at the opera",
    "artista ":"Freddy Mercury ",
    "precio ":780,
    "codigo":302,
    "stock ":6
}
vinilo=[vinilo1, vinilo2,vinilo3,vinilo4]
op=1
total_cuenta=0
# RF-02: Menu principal interactivo repetido con ciclo while hasta elegir salir (7)
while op!=7:
 print("-----tienda de vinilos----")
 print("1.agregar vinilo")
 print("2.ver vinilo ")
 print("3.modificar información de un vinilo")
 print("4.comprar vinilo")
 print("5.pagar compra")
 print("6.mostrar los vinilos registrados ")
 print("7.salir")
 op=int(input("ingresa una opción:"))
 codigos=[]
 for disco in vinilo:
  codigos.append(disco["codigo"])
 # RF-03: Registrar nuevo vinilo validando que el codigo no este repetido
 if(op==1):
    print("----AGREGAR VINILO---")
    codigo=int(input("ingresa el código del  nuevo vinilo"))
    if codigo in codigos:
       print("Error: ese codigo ya esta registrado.")
    else:
      nuevo_vinilo={
          "nombre de el album":input("ingresa el nombre del álbum  :"),
          "nombre del artista":input("ingresa el nombre del artista  ."),
          "precio" : float(input("ingresa el precio del vinilo : ")),
          "codigo" : float(input("ingresael codigo del vinilo : ")),
          "stock" : float(input("ingresa la cantidad en stock : "))
  }
      vinilo.append(nuevo_vinilo)
      print("vinilo agregado correctamente.")
      # RF-04: Buscar vinilo por codigo y mostrar su informacion o avisar si no existe
 elif(op==2):
      print("----VER VINILO POR CODIGO")
      codigo=int(input("ingresa el vodigo del vinilo"))
      if codigo in codigos:
        for disco in vinilo:
          if disco["codigo"]==codigo:
                  print(disco)
      else:
          print("Error:ese código no existe. ")

              # RF-05: Modificar informacion de un vinilo existente por su codigo
 elif(op==3):
  print("---MODIFICAR INFORMACIÓN DE VINILO---")
  codigo=int(input("ingresa el código del vinilo a modificar: "))
  if codigo in codigos:
   for disco in vinilo:
    if disco["codigo"]==codigo:
       disco["album"]=input("ingresa el nuevo nombre del álbum")
       disco["artista"]=input("ingresa el nuevo nombre del artista")
       disco["precio"]=float(input("ingresa el nuevo precio"))
       disco["stock"]=int(input("ingresa la nueva cantidad en stock"))
       print("información modificada correctamente ")
 # RF-06: Comprar vinilo verificando codigo, stock, descontando unidades y acumulando total
 elif(op==4):
  print("---COMPRAR VINILO---")
  codigo=int(input("ingresa el codigo del vinilo a comprar:"))
  for disco in vinilo:
         if disco["codigo"]==codigo:
          cantidad=int(input("cuantos vinilos quieres comprar: "))
          if cantidad<=disco["stock"]:
            disco["stock"]=disco["stock"]-cantidad
            total_cuenta=total_cuenta+(cantidad*disco["precio "])
            print("vinilo agregado. Total a pagar:", total_cuenta)
          else:
            print("Error: no hay suficiente stock.")
         else:
            cont=cont+1
          #print("Error:ese codigo no existe.")
          # RF-07: Pagar compra mostrando total, pidiendo pago, calculando cambio y reiniciando cuenta
 elif(op==5):
  print("-----PAGAR COMPRA-----")
  print("Total a pagar:", total_cuenta)
  pago=float(input("ingresa con cuanto vas a pagar: "))
  if pago>=total_cuenta:
    print("Compra pagada tu cambio es:", pago-total_cuenta)
    total_cuenta=0
  else:
    print("Error: dinero insuficiente.")
    # RF-08: Mostrar todos los vinilos registrados en la tienda
 elif(op==6):
  print("-----VINILOS REGISTRADOS-----")
  for disco in vinilo:
    print(disco)
    # RF-09: Salir del sistema
 elif(op==7):
  print("gracias por visitar la tienda de vinilos")