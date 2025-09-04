
def read_tiff_from_file(path):
    """
    loading tiff file as 3d volume
    ----------
    Parameters
    path :
        str, file path
    Returns:
        array, volume
    ----------
    """
    import tifffile
    tiff = tifffile.imread(path)
    return tiff

