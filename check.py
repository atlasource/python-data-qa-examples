from pathlib import Path
import sys
import subprocess

expected = {'csv_orders.py': '4', 'json_orders.py': "keep / clear / write ''", 'qa_orders.py': '[True, False, True]', 'data_orders.py': '20', 'roi_orders.py': '248.00 | 2576.00\n-11.20 | -534.40', 'diff_orders.py': '003,5'}
for file, output in expected.items():
    actual = subprocess.check_output(
        [sys.executable, '-I', str(Path(__file__).with_name(file))],
        text=True, timeout=10
    ).strip()
    if actual != output:
        raise AssertionError(file)
    print('OK', file)
