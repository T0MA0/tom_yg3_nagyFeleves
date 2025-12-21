# Nagy Projekt - TurtleBot3 Autonóm Navigáció

Ez a projekt egy autonóm mobil robot navigációs rendszert demonstrál a **ROS 2 Humble** keretrendszer és a **TurtleBot3** platform segítségével. A rendszer integrálja a **Gazebo** fizikai szimulációt és az **Rviz2** valós idejű vizualizációt. A környezet feltérképezéséhez a **SLAM Toolbox**-ot használja, amely dinamikusan generál 2D-s térképet, miközben a robot felfedezi az ismeretlen területet. Az útvonaltervezésért és az intelligens akadályelkerülésért az ipari sztenderdnek számító **Navigation2 (Nav2)** stack felel, biztosítva a biztonságos és hatékony közlekedést. A csomag egyedi **Python scripteket** tartalmaz, amelyek különböző autonóm módon vezérlik a robotot a szimulált környezetben. Egy központi indítófájl segítségével könnyedén válthatunk a különböző üzemmódok között egyetlen paraméter megadásával(0(alap),2,3). Két szimulált környezetben próbáltam ki a két vezérlési megközelítést, a tesztek azt adtak eredményűl hogy a kis környezetben ahol nem egy egész házat kellett feltérképezni, ott az explorer_2.py nevezetű vezérlés bizonyúlt optimálisnak az explorer_3.py vezérlésel szemben. A második környezetben pedig egy egész házaban próbáltam meg nézni hogy hogyan teljesítenek a vezérlések, és ebbem a környezetben pedig az explorer_3.py nyert mert több részt tudot le szkennelni mint az explorer_2.py. Sajnos egy egész ház szkenneléséhez nem bizonyúltak elég kifonomúltnak egyik vezérlés sem.

##  Követelmények és Technológiák

A projekt futtatásához az alábbi szoftverek és csomagok szükségesek:

* **ROS 2 Humble** (Desktop telepítés ajánlott)
* **Gazebo Classic**: A fizikai szimulációhoz.
* **Rviz2**: A vizualizációhoz (térkép, lézer, robot állapot megjelenítése).
* **SLAM Toolbox**: A valós idejű térképezéshez.
* **Navigation2 (Nav2)**: Az autonóm útvonaltervezéshez és akadályelkerüléshez.
* **TurtleBot3 Packages**: A robot modellje és szimulációs fájljai.
* **Python 3**: A vezérlő szkriptek futtatásához.


##  Telepítés
   ```
    cd ~/ros2_ws/src
    git clone https://github.com/T0MA0/tom_yg3_nagyFeleves
    ```
##  ROS2 függőségek telepítése
    cd ~/ros2_ws
    rosdep install --from-paths src --ignore-src -r -y
    
##  Csomag felépítés
    colcon build --packages-select nagy
    source install/setup.zsh

##  Használat
    **Csak szimuláció:**
    ```
    export TURTLEBOT3_MODEL=waffle
    ros2 launch nagy start.launch.py verzio:=0
    ```
    **Explorer_2 vezérlés**
    ```
    export TURTLEBOT3_MODEL=waffle
    ros2 launch nagy start.launch.py verzio:=2
    ```
    **Explorer_3 vezérlés**
    ```
    export TURTLEBOT3_MODEL=waffle
    ros2 launch nagy start.launch.py verzio:=3
    ```
    
    
```mermaid
graph TD
    %% Stílusok definiálása
    classDef user fill:#f9f,stroke:#333,stroke-width:2px;
    classDef sim fill:#e1f5fe,stroke:#0277bd,stroke-width:2px;
    classDef ros fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px;
    classDef script fill:#fff9c4,stroke:#fbc02d,stroke-width:2px;

    User((Felhasználó)):::user -->|ros2 launch| Launch[start_mission.launch.py]

    subgraph "ROS 2 Rendszer"
        direction TB
        Launch --> Gazebo[Gazebo Szimuláció]:::sim
        Launch --> SLAM[SLAM Toolbox]:::ros
        Launch --> Nav2[Navigation2 Stack]:::ros
        Launch --> Rviz[Rviz2 Vizualizáció]:::ros
        Launch --> Explorer[Explorer Script (Python)]:::script
    end

    %% Adatfolyamok
    Gazebo -->|/scan (Lidar)| SLAM
    Gazebo -->|/scan, /odom| Nav2
    SLAM -->|/map (Térkép)| Nav2
    SLAM -->|/map| Rviz
    
    Nav2 -->|/cmd_vel (Mozgás)| Gazebo
    Explorer -->|Goal Pose / Action| Nav2
    
    %% Vizualizáció
    Nav2 -.->|Path & Costmap| Rviz
    Gazebo -.->|Robot Model| Rviz





