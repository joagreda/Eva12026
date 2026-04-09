protocolo = input("Ingrese protocolo: ")

if protocolo == "OSPF":
    print("El protocolo OSPF tiene distancia administrativa 110")
elif protocolo == "RIP":
    print("El protocolo RIP tiene distancia administrativa 120")
elif protocolo == "EIGRP":
    print("El protocolo EIGRP tiene distancia administrativa 90")
elif protocolo == "BGP":
    print("El protocolo BGP tiene distancia administrativa 20")
else:
    print("Protocolo no reconocido")