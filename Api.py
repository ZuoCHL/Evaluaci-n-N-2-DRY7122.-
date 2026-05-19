import requests
import urllib.parse


key = "8f4d2b5d-dd27-48c4-9778-988c8ff70691"
route_url = "https://graphhopper.com/api/1/route?"
geocode_url = "https://graphhopper.com/api/1/geocode?"

def get_coords(ciudad):
    url = geocode_url + urllib.parse.urlencode({"q": ciudad, "limit": "1", "key": key})
    respuesta = requests.get(url).json()
    lat = respuesta["hits"][0]["point"]["lat"]
    lng = respuesta["hits"][0]["point"]["lng"]
    return lat, lng

while True:
    print("\n--- Calculadora de Rutas ---")
    origen = input("Ingresa Ciudad de Origen (o 'q' para salir): ")
    if origen.lower() == 'q':
        break
    destino = input("Ingresa Ciudad de Destino (o 'q' para salir): ")
    if destino.lower() == 'q':
        break

    try:
        lat_origen, lng_origen = get_coords(origen)
        lat_destino, lng_destino = get_coords(destino)
        
        opciones = {"point": [f"{lat_origen},{lng_origen}", f"{lat_destino},{lng_destino}"], "vehicle": "car", "key": key}
        url_ruta = route_url + urllib.parse.urlencode(opciones, doseq=True)
        res_ruta = requests.get(url_ruta).json()
        
        distancia_km = res_ruta["paths"][0]["distance"] / 1000
        tiempo_ms = res_ruta["paths"][0]["time"]
        
    
        segundos = int((tiempo_ms / 1000) % 60)
        minutos = int((tiempo_ms / (1000 * 60)) % 60)
        horas = int((tiempo_ms / (1000 * 60 * 60)) % 24)
        
        
        litros_combustible = distancia_km / 12 
        
      
        print(f"\nNarrativa del viaje:")
        print(f"La distancia entre {origen} y {destino} es de {distancia_km:.2f} km.")
        print(f"La duración del viaje es de {horas:02d} horas, {minutos:02d} minutos y {segundos:02d} segundos.")
        print(f"El combustible requerido para el viaje es de {litros_combustible:.2f} litros.")
        
    except Exception as e:
        print("Error al calcular la ruta. Verifica los nombres de las ciudades.", e)