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
| How to deduplicate four CSV rows without losing an order line<br>Por qué dos pedidos pueden necesitar tres filas | [csv_orders.py](./csv_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-csv-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=csv_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-csv?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=csv_es) |
| A missing JSON key and a null value need different tests<br>Una clave ausente y un valor nulo requieren pruebas distintas | [json_orders.py](./json_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-json-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=json_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-json?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=json_es) |
| The checkout boundary case most happy paths miss<br>Cómo probar el límite de un cupón en el carrito | [qa_orders.py](./qa_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-qa-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=qa_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-qa?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=qa_es) |
| Make a random order fixture fail the same way twice<br>Cómo reproducir un fallo con pedidos ficticios | [data_orders.py](./data_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-data-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=data_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-data?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=data_es) |
| When saving 14 hours a month still loses money<br>Cuándo ahorrar 14 horas al mes sigue costando dinero | [roi_orders.py](./roi_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-roi-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=roi_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-roi?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=roi_es) |
| One inserted line can make every later row look different<br>Cómo aislar una línea nueva sin marcar todo el archivo | [diff_orders.py](./diff_orders.py) | [EN](https://atlasource.cocoacove1.chatgpt.site/tools-diff-en?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=diff_en) · [ES](https://atlasource.cocoacove1.chatgpt.site/tools-diff?utm_source=github&utm_medium=repository&utm_campaign=free_tools&utm_content=diff_es) |

## Reading the results / Interpretación

Each browser link opens the corresponding free Atlas Commerce tool. The web tools and Python examples are complementary exercises. For example, the CSV script detects line conflicts while the web cleaner keeps the first match. The ROI script adds a time-reuse scenario.

Los enlaces abren herramientas gratuitas de Atlas Commerce. Las herramientas y los ejemplos son complementarios. Por ejemplo, el script CSV detecta conflictos por línea y la calculadora en Python añade escenarios de aprovechamiento del tiempo.

The exercises use generated examples. Never paste customer records or secrets into public issues. / No publiques datos de clientes ni secretos en incidencias.
