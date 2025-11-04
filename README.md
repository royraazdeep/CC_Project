# Project: UAV-Assisted MEC Task Offloading Simulator



This project is a Python-based simulation of a multi-UAV-assisted Mobile Edge Computing (MEC) network. Its purpose is to simulate and compare the performance of different meta-heuristic algorithms (ACO, PSO, and GA) for the task offloading problem.



The model, constraints, and objective are based on the research paper: "Delay Minimization for Offloaded Tasks in UAV-assisted Mobile Edge Computing using Ant Colony Optimization" by Ahmed \& Ahmed (2024).



## Project Structure



The project is organized into the following folders and files:



project/

├── main.py

│

├── core/

│   ├── entities.py

│   └── simulator.py

│

├── algorithms/

│   ├── aco.py

│   ├── pso.py

│   └── ga.py

│

├── plotter/

│   └── graph\_plotter.py

│

└── output/

&nbsp;   └── uav\_mec\_comparison.png





## Requirements



You will need Python 3.x and the following libraries:



numpy



matplotlib



You can install them using pip:


```python
pip install numpy matplotlib
```





## How to Run



Ensure all files and folders are arranged in the correct structure as shown above.



Open your terminal or command prompt.



Navigate to the root directory of the project (the folder containing main.py).



Run the main script from this root directory:



```python
python main.py
```





Note: It is important that you run main.py from the root folder. Running it from a sub-folder will cause ModuleNotFoundError due to the import paths.



## Output



The script will print the simulation progress to the console (e.g., "Running simulation for 10 users...").



When finished, it will save a PNG image named "uav\_mec\_comparison.png" in the output/ folder. This image contains three plots comparing the Average Delay, Average Energy, and Success Rate of the ACO, PSO, and GA algorithms.



## Reference



This simulation is based on the model described in:

Ahmed, T., \& Ahmed, J. (2024). Delay Minimization for Offloaded Tasks in UAV-assisted Mobile Edge Computing using Ant Colony Optimization. 2024 6th International Conference on Sustainable Technologies for Industry 5.0 (STI). DOI: 10.1109/STI64222.2024.10950898.

