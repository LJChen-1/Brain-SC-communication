from ..utils import file_traverse
import os
import pandas as pd


def load_projection_file(path, **kwargs):
    projection={}
    files = file_traverse(path, **kwargs)
    for fname in files:
        name = ("_").join(os.path.basename(fname).split("_")[3:])[:-4]
        data = pd.read_csv(fname,header=0)
        data = data.set_index(data.columns[0])
        projection[name] = data
    return projection