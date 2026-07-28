# CyberAcademy-Arcade

**CyberAcademy-Arcade** es un repositorio, de tipo una suite de juegos interactivos y simuladores visuales en 2D desarrollados en Python y Pygame. Está diseñada para enseñar conceptos fundamentales de **Ciberseguridad, Inteligencia Artificial, Redes de Computadores e Infraestructura Crítica IoT** mediante mecánicas de juego en tiempo real.

Nota. Espero poder actualizarlo con algunos mas mini juegos para poder continuar aprendiendo sobre distintos conceptos fundamentales de tech. 

## Módulos Interactivos

El proyecto cuenta con 4 módulos educativos principales accesibles desde un menú/launcher unificado:

| Módulo | Área de Estudio | Conceptos Clave |
| :--- | :--- | :--- |
| **🛡️ Red Vs Blue** | Ciberseguridad Defensiva | Reglas de Firewall, IDS/IPS, monitoreo de paquetes, detección de ataques en tiempo real. |
| **🧠 NeuroArchitect** | IA & Aprendizaje Automático | Perceptrón simple, ajuste de pesos ($w$), sesgo ($b$), funciones de activación y convergencia. |
| **🌐 PacketRoute** | Redes de Computadores | Direccionamiento IP, subredes CIDR, etiquetas VLAN (802.1Q), TTL (*Time To Live*) y control de congestión. |
| **📡 IoT GridDefend** | Ciberseguridad IoT / SCADA | Propagación lateral de botnets (tipo Mirai), parches de firmware, aislamiento de red y mitigación de DDoS. |


## Requisitos Previos e Instalación

### 1. Requisitos
* **Python 3.9+**
* `pip` (gestor de paquetes de Python)

### 2. Clonar el Repositorio
```bash
git clone [https://github.com/tu-usuario/cyberAcademy-arcade.git](https://github.com/tu-usuario/cyberAcademy-arcade.git)
cd cyber-learning-arcade
```

### 3. Crear y Activar Entorno Virtual (Recomendado)
```Bash
# En Linux/macOS
python3 -m venv venv
source venv/bin/activate

# En Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 4. Instalar Dependencias
```Bash
pip install -r requirements.txt
```

## Estructura del Repositorio
El proyecto utiliza una arquitectura modular donde el motor de interfaz (core) se comparte entre todos los juegos:

```text
cyberAcademy-arcade/
├── main.py                  # Launcher unificado del arcade (Menú de selección)
├── requirements.txt         # Lista de dependencias (Pygame, NumPy, Matplotlib)
├── README.md                # Documentación principal
│
├── core/                    # Engine Base (Componentes reutilizables)
│   ├── __init__.py          # Módulo de inicialización Python
│   ├── network_node.py      # Abstracción de Nodos de Red / Neuronas / Servidores
│   └── visual_terminal.py   # Consola Hacker / Visualizador de logs CLI
│
└── modules/                 # Módulos de juegos educativos
    ├── __init__.py          # Módulo de inicialización Python
    ├── red_vs_blue.py       # Simulación de Firewall & IDS
    ├── neuro_architect.py   # Simulador de Perceptrón / Redes Neuronales
    ├── packet_route.py      # Simulador de Enrutamiento IP & VLANs
    └── iot_grid_defend.py   # Simulación de Botnets en Redes IoT / SCADA
```


## Cómo Ejecutar
Para iniciar la aplicación y desplegar el menú de selección:

```Bash
python main.py
```

### Controles Generales en el Launcher
Flecha Arriba / Abajo: Navegar entre las opciones del menú.

Enter: Seleccionar e iniciar un módulo.

ESC: Salir del módulo actual y regresar al menú principal.

## Descripción Detallada de Módulos
1. 🛡️ Red Vs Blue
Toma el rol de un operador SOC defensivo. Filtra el tráfico de red entrustado hacia la infraestructura interna, bloqueando vectores de ataque conocidos antes de que comprometan el servidor.

2. 🧠 NeuroArchitect
Visualiza cómo aprende un perceptrón en tiempo real. Ajusta hiperparámetros, observa la modificación de pesos y comprende el comportamiento de la frontera de decisión en modelos de IA.

3. 🌐 PacketRoute
Actúa como el motor de enrutamiento de un core router. Ajusta reglas de filtrado e interfaces para dirigir paquetes de datos a sus subredes correspondientes respetando sus etiquetas de VLAN.

4. 📡 IoT GridDefend
Monitorea una red de infraestructura crítica compuesta por sensores y medidores inteligentes. Detecta el "Paciente Cero" de una botnet, aplica parches de seguridad de firmware y aisla nodos infectados para evitar un ataque DDoS masivo.