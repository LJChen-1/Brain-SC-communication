import pandas as pd


def load_swc_file(
    data_file_name,
):
    """Loads swc files from `data_file_name`.
    The swc file is a general file format that records neuron skeleton structure.
    More infomation about swc format introduced in https://neuroinformatics.nl/swcPlus/.
    Parameters
    ----------
    data_file_name : str
        File path of swc file to be loaded.

    Returns
    -------
    data : ndarray of shape (n_points, n_features)
        A 2D array with each row representing one point and each column representing the features of a given point.
    """
    data = pd.read_csv(data_file_name,
                       sep=' ',
                       comment='#',
                       header=None,
                       names=['id', 'type', 'x', 'y', 'z', 'radium', 'parent'],
                       float_precision='round_trip',
                       ).dropna(axis=0)
    data.index = data.id
    return data
