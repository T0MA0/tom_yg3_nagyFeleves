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
```r
cd ~/ros2_ws/src
git clone https://github.com/T0MA0/tom_yg3_nagyFeleves
```
##  ROS2 függőségek telepítése
```r
cd ~/ros2_ws
rosdep install --from-paths src --ignore-src -r -y
```
##  Csomag felépítés
```r
colcon build --packages-select nagy
source install/setup.zsh
```
##  Használat
**Csak szimuláció:**
```r
export TURTLEBOT3_MODEL=waffle
ros2 launch nagy start.launch.py verzio:=0
```
**Explorer_2 vezérlés**
```r
export TURTLEBOT3_MODEL=waffle
ros2 launch nagy start.launch.py verzio:=2
```
![Második környezet szkennelés](images/terkepezes.png)
**Explorer_3 vezérlés**
```r
export TURTLEBOT3_MODEL=waffle
 ros2 launch nagy start.launch.py verzio:=3
```
![Második környezet maximális szkennelés](images/explorer_3.png)

##  Első környezet
![Elsö környezet](images/elsokörnyezet.png)

##  Második környezet
![Második környezet](images/masodikkornyezet.png)



## Diagram

```mermaid
graph LR
    %% Node-ok definiálása
    Explorer([Explorer Script])
    Nav2[Navigation2 Stack]
    SLAM[SLAM Toolbox]
    Gazebo[Gazebo Szimuláció]

    %% Kapcsolatok (Topicok)
    Gazebo -- /scan --> SLAM
    Gazebo -- /scan --> Nav2
    Gazebo -- /odom --> Nav2
    
    SLAM -- /map --> Nav2
    
    Explorer -- /navigate_to_pose --> Nav2
    
    Nav2 -- /cmd_vel --> Gazebo
```





