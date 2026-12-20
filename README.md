# CHESS
Esta es una practica de programacion para el desarrollo de un programa que simule el juego de mesa.

## Ejecutar en Linux

```bash
python3 -m venv venv
venv/bin/python -m pip install --upgrade pip
venv/bin/python -m pip install -r requirements.txt
venv/bin/python main.py
```

## Crear un ejecutable Linux

Desde la raíz del proyecto, instala las dependencias de compilación y genera
un único ejecutable que incluye Python, Pygame y sus recursos:

```bash
python3 -m venv venv
venv/bin/python -m pip install --upgrade pip
venv/bin/python -m pip install -r requirements-build.txt
venv/bin/python -m PyInstaller --noconfirm --clean --onefile --name CHESS main.py
```

El ejecutable queda en `dist/CHESS`. Puedes iniciarlo con:

```bash
./dist/CHESS
```

El archivo se debe compilar en Linux para Linux. Para facilitar su uso en otras
distribuciones, compílalo en una versión de Linux igual o más antigua que la
del sistema donde se ejecutará. El sistema destino debe tener un entorno gráfico.
