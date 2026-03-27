import heapq
import networkx as nx
import matplotlib.pyplot as plt

# --- MOTOR LÓGICO ---
def dijkstra(grafo, inicio, destino):
    distancias = {estacion: float('inf') for estacion in grafo}
    distancias[inicio] = 0
    predecesores = {estacion: None for estacion in grafo}
    prioridad = [(0, inicio)]
    
    while prioridad:
        distancia_actual, u = heapq.heappop(prioridad)
        if u == destino: break
        if distancia_actual > distancias[u]: continue
            
        for vecino, peso in grafo.get(u, []):
            camino = distancia_actual + peso
            if camino < distancias[vecino]:
                distancias[vecino] = camino
                predecesores[vecino] = u
                heapq.heappush(prioridad, (camino, vecino))
                
    return distancias.get(destino, float('inf')), predecesores

def obtener_ruta(predecesores, destino):
    ruta = []
    actual = destino
    while actual is not None:
        ruta.insert(0, actual)
        actual = predecesores.get(actual)
    return ruta

# --- FUNCIÓN DE REPRESENTACIÓN GRÁFICA ---
def dibujar_grafo(red):
    print("\n🎨 Generando mapa... (Cierra la ventana para volver al menú)")
    G = nx.Graph()
    for estacion, conexiones in red.items():
        for vecino, peso in conexiones:
            G.add_edge(estacion, vecino, weight=peso)

    # Coordenadas exactas para evitar colisiones
    pos = {
        # L1 (Vertical)
        'Villa Zaita': (0, 14), 'San Isidro': (0, 13), 'Los Andes': (0, 12),
        'Pan De Azucar': (0, 11), 'San Miguelito': (0, 10), 'Pueblo Nuevo': (0, 9),
        '12 De Octubre': (0, 8), 'El Ingenio': (0, 7), 'Fernandez De Cordoba': (0, 6),
        'Via Argentina': (0, 5), 'Iglesia Del Carmen': (0, 4), 'Santo Tomas': (0, 3),
        'Loteria': (0, 2), '5 De Mayo': (0, 1), 'Albrook': (0, 0),
        # L2 (Horizontal - con más espacio entre nodos: 3 unidades)
        'Paraiso': (3, 10), 'Cincuentenario': (6, 10), 'El Crisol': (9, 10),
        'Villa Lucre': (12, 10), 'Brisas Del Golf': (15, 10), 'Cerro Viento': (18, 10),
        'San Antonio': (21, 10), 'Pedregal': (24, 10), 'Don Bosco': (27, 10),
        'Corredor Sur': (30, 10), 'Las Mañanitas': (33, 10), 'Hospital Del Este': (36, 10),
        'Altos De Tocumen': (39, 10), '24 De Diciembre': (42, 10), 'Nuevo Tocumen': (45, 10),
        # Ramal Aeropuerto
        'ITSE': (30, 8), 'Aeropuerto': (30, 6)
    }

    plt.figure(figsize=(20, 10))
    
    # Dibujar las líneas grises de fondo
    nx.draw_networkx_edges(G, pos, width=4, edge_color='lightgray', alpha=0.6)
    
    # Dibujar estaciones por tipo
    l1 = [n for n in G.nodes if pos[n][0] == 0 and n != 'San Miguelito']
    l2 = [n for n in G.nodes if pos[n][0] > 0 and n not in ['San Miguelito', 'Corredor Sur']]
    
    nx.draw_networkx_nodes(G, pos, nodelist=l1, node_color='#DA291C', node_size=400) # Rojo
    nx.draw_networkx_nodes(G, pos, nodelist=l2, node_color='#00A351', node_size=400) # Verde
    nx.draw_networkx_nodes(G, pos, nodelist=['San Miguelito', 'Corredor Sur'], 
                           node_color='orange', node_size=900, edgecolors='black') # Transbordos

    # --- LÓGICA DE TEXTO PARA EVITAR SOLAPAMIENTO ---
    for nodo, (x, y) in pos.items():
        if x == 0:
            plt.text(x - 0.5, y, nodo, fontsize=9, fontweight='bold', 
                     ha='right', va='center', family='sans-serif')
        elif y == 10:
            nombre_ajustado = nodo.replace(" ", "\n") if len(nodo) > 12 else nodo
            plt.text(x, y + 0.6, nombre_ajustado, fontsize=8, fontweight='bold', 
                     ha='left', va='bottom', rotation=45)
        else:
            # Ramal: Texto a la derecha de los nodos
            plt.text(x + 0.6, y, nodo, fontsize=9, fontweight='bold', ha='left', va='center')

    # Mostrar minutos (pesos) en las líneas
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=7, alpha=0.7)

    plt.title("MAPA ESQUEMÁTICO: RED METRO DE PANAMÁ", fontsize=18, pad=40)
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
# --- RED METRO DE PANAMÁ: L1 (Norte-Sur) y L2 (Este) ---
red_transporte = {
    # LÍNEA 1: Villa Zaita -> Albrook
    'Villa Zaita': [('San Isidro', 4)], 'San Isidro': [('Villa Zaita', 4), ('Los Andes', 3)],
    'Los Andes': [('San Isidro', 3), ('Pan De Azucar', 3)], 'Pan De Azucar': [('Los Andes', 3), ('San Miguelito', 2)],
    'San Miguelito': [('Pan De Azucar', 2), ('Pueblo Nuevo', 2), ('Paraiso', 3)],
    'Pueblo Nuevo': [('San Miguelito', 2), ('12 De Octubre', 2)], '12 De Octubre': [('Pueblo Nuevo', 2), ('El Ingenio', 2)],
    'El Ingenio': [('12 De Octubre', 2), ('Fernandez De Cordoba', 2)], 'Fernandez De Cordoba': [('El Ingenio', 2), ('Via Argentina', 2)],
    'Via Argentina': [('Fernandez De Cordoba', 2), ('Iglesia Del Carmen', 2)], 'Iglesia Del Carmen': [('Via Argentina', 2), ('Santo Tomas', 2)],
    'Santo Tomas': [('Iglesia Del Carmen', 2), ('Loteria', 2)], 'Loteria': [('Santo Tomas', 2), ('5 De Mayo', 2)],
    '5 De Mayo': [('Loteria', 2), ('Albrook', 2)], 'Albrook': [('5 De Mayo', 2)],

    # LÍNEA 2: San Miguelito -> Nuevo Tocumen
    'Paraiso': [('San Miguelito', 2), ('Cincuentenario', 2)],
    'Cincuentenario': [('Paraiso', 2), ('El Crisol', 2)],
    'El Crisol': [('Cincuentenario', 2), ('Villa Lucre', 2)],
    'Villa Lucre': [('El Crisol', 2), ('Brisas Del Golf', 2)],
    'Brisas Del Golf': [('Villa Lucre', 2), ('Cerro Viento', 2)],
    'Cerro Viento': [('Brisas Del Golf', 2), ('San Antonio', 2)],
    'San Antonio': [('Cerro Viento', 2), ('Pedregal', 2)],
    'Pedregal': [('San Antonio', 2), ('Don Bosco', 2)],
    'Don Bosco': [('Pedregal', 2), ('Corredor Sur', 2)],
    'Corredor Sur': [('Don Bosco', 2), ('Las Mañanitas', 2), ('ITSE', 3)], # Bifurcación aquí
    'Las Mañanitas': [('Corredor Sur', 2), ('Hospital Del Este', 2)],
    'Hospital Del Este': [('Las Mañanitas', 2), ('Altos De Tocumen', 2)],
    'Altos De Tocumen': [('Hospital Del Este', 2), ('24 De Diciembre', 2)],
    '24 De Diciembre': [('Altos De Tocumen', 2), ('Nuevo Tocumen', 2)],
    'Nuevo Tocumen': [('24 De Diciembre', 2)],

    # RAMAL AEROPUERTO
    'ITSE': [('Corredor Sur', 3), ('Aeropuerto', 3)],
    'Aeropuerto': [('ITSE', 3)]
}
# --- MENÚ ---
def menu():
    while True:
        print("\n" + "=".center(45, "="))
        print("  SISTEMA DE TRANSPORTE URBANO  ")
        print("=".center(45, "="))
        print(" [ M ] VER MAPA VISUAL")
        print(" [ R ] BUSCAR UNA RUTA")
        print(" [ S ] SALIR")
        print("-" * 45)
        
        opcion = input("Selecciona una opción: ").strip().upper()

        if opcion == 'M':
            dibujar_grafo(red_transporte)
        
        elif opcion == 'R':
            estaciones = sorted(list(red_transporte.keys()))
            print("\nEstaciones:")
            for i in range(0, len(estaciones), 2):
                linea = f" • {estaciones[i]:<20}"
                if i+1 < len(estaciones): linea += f" • {estaciones[i+1]}"
                print(linea)
            
            inicio = input("\nDesde dónde?: ").strip().title()
            destino = input("A dónde vas?: ").strip().title()
            
            if inicio in red_transporte and destino in red_transporte:
                dist, pred = dijkstra(red_transporte, inicio, destino)
                ruta = obtener_ruta(pred, destino)
                print(f"\nRESULTADO: {dist} min | {' ➔ '.join(ruta)}")
            else:
                print("\nEstación no reconocida.")
        
        elif opcion == 'S':
            print("Saliendo del sistema...")
            break

if __name__ == "__main__":
    menu()