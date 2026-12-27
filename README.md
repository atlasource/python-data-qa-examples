# Six small Python experiments for data and QA

**English · Español** — [Atlas Commerce](https://sites.google.com/view/atlasource) · [Free tools / Herramientas gratis](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools)

Run one exercise from the repository directory with Python 3.9+ and no third-party packages. Each file includes sample input, assertions and an expected result. No network access or account required.

Ejecuta cada ejercicio con Python 3.9 o superior. Cada archivo contiene datos ficticios y comprobaciones. Cambia un dato y vuelve a ejecutar para comprobar tu hipótesis.

```sh
python3 csv_orders.py
python3 check.py
```

| Exercise / Ejercicio | Python | Browser / Navegador |
|---|---|---|
| How to deduplicate four CSV rows without losing an order line<br>Por qué dos pedidos pueden necesitar tres filas | [csv_orders.py](./csv_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=csv_tools) |
| A missing JSON key and a null value need different tests<br>Una clave ausente y un valor nulo requieren pruebas distintas | [json_orders.py](./json_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=json_tools) |
| The checkout boundary case most happy paths miss<br>Cómo probar el límite de un cupón en el carrito | [qa_orders.py](./qa_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=qa_tools) |
| Make a random order fixture fail the same way twice<br>Cómo reproducir un fallo con pedidos ficticios | [data_orders.py](./data_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=data_tools) |
| When saving 14 hours a month still loses money<br>Cuándo ahorrar 14 horas al mes sigue costando dinero | [roi_orders.py](./roi_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=roi_tools) |
| One inserted line can make every later row look different<br>Cómo aislar una línea nueva sin marcar todo el archivo | [diff_orders.py](./diff_orders.py) | [Atlas Tools · EN / ES](https://sites.google.com/view/atlasource/herramientas?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=diff_tools) |

## Reading the results / Interpretación

Each browser link opens the corresponding free Atlas Commerce tool. The web tools and Python examples are complementary exercises. For example, the CSV script detects line conflicts while the web cleaner keeps the first match. The ROI script adds a time-reuse scenario.
