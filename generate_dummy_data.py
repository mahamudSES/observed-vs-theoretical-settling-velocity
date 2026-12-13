from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
rows = []
for water in ['FRESHWATER', 'SEAWATER']:
    for treatment in ['CONTROL', 'PET1', 'PVC1', 'PVC2']:
        for label, low, high in [('297–595 µm', 297, 595), ('595–1190 µm', 595, 1190), ('>1190 µm', 1191, 1800)]:
            for _ in range(20):
                d = rng.uniform(low, high)
                v = 11000 * (d / 400)**0.85 * rng.lognormal(0, 0.25)
                rows.append([water, treatment, label, round(d, 2), round(v, 2)])
root = Path(__file__).resolve().parent if '__file__' in globals() else Path.cwd()
(root / 'data').mkdir(exist_ok=True)
pd.DataFrame(rows, columns=['WATERSHED', 'Treatment', 'Size range', 'Feret (µm)', 'Velocity (µm/s)']).to_csv(root / 'data/synthetic_settling_data.csv', index=False)
