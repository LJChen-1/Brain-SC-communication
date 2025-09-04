import os
import warnings
from snat.neuron import NeuObj
from snat.neuron_tree import NeuTree
from ._swc_io import load_swc_file


def load_neuron_list(
    path_list: list,
    id_list=[],
    species_list=[],
    sample_list=[],
    name_list=[],
    flip=False,
    **kwargs,
):
    """Loads neuron from `path_list` as a list of NeuObj. Neurons attributes are defined by the attr lists. The parameters must have same length, otherwise they will be reassigned.

    Parameters
    ----------
    path_list : list, a path list of swc files.
    id_list : list, the id list for neurons in path_list. The list length must be same with `path_list`.
    species_list : list, the species name list for for neurons in path_list. The list length must be same with `path_list`.
    sample_list : list, the sample id list for for neurons in path_list. The list length must be same with `path_list`.
    name_list : list, the sample name list for for neurons in path_list. The list length must be same with `path_list`.

    Returns
    -------
    neu_list : list, a list of NeuObj which load from `path_list`.
    """
    id_list, species_list, sample_list, name_list = __init_neuron_list_parameter(
        path_list, id_list, species_list, sample_list, name_list)
    neu_list = []
    try:
        for file, id, species, sample, name in zip(path_list, id_list, species_list, sample_list, name_list):
            try:
                obj = NeuObj(
                    data=load_swc_file(file),
                    id=id,
                    species=species,
                    sample=sample,
                    name=name,
                    file=file)
                if(flip):
                    obj.flip()
                if(obj.is_data_legal()):
                    neu_list.append(obj)
            except Exception as e:
                print(e.args)
    except Exception as e:
        print(e.args)
    return neu_list


def load_neuron_tree_list(
    path_list: list,
    id_list=[],
    species_list=[],
    sample_list=[],
    name_list=[],
    flip=False,
    **kwargs,
):
    """Loads neuron from `path_list` as a list of NeuObj. Neurons attributes are defined by the attr lists. The parameters must have same length, otherwise they will be reassigned.

    Parameters
    ----------
    path_list : list, a path list of swc files.
    id_list : list, the id list for neurons in path_list. The list length must be same with `path_list`.
    species_list : list, the species name list for for neurons in path_list. The list length must be same with `path_list`.
    sample_list : list, the sample id list for for neurons in path_list. The list length must be same with `path_list`.
    name_list : list, the sample name list for for neurons in path_list. The list length must be same with `path_list`.

    Returns
    -------
    neu_list : list, a list of NeuObj which load from `path_list`.
    """
    id_list, species_list, sample_list, name_list = __init_neuron_list_parameter(
        path_list, id_list, species_list, sample_list, name_list)
    neu_list = []
    try:
        for file, id, species, sample, name in zip(path_list, id_list, species_list, sample_list, name_list):
            try:
                obj = NeuTree(
                    data=load_swc_file(file),
                    id=id,
                    species=species,
                    sample=sample,
                    name=name,
                    file=file)
                if(flip):
                    obj.flip()
                if(obj.is_data_legal()):
                    neu_list.append(obj)
            except Exception as e:
                print(e.args)
    except Exception as e:
        print(e.args)
    return neu_list


def __init_neuron_list_parameter(
    path_list=[],
    id_list=[],
    species_list=[],
    sample_list=[],
    name_list=[],
):
    if(not __is_equal_length(path_list, id_list)):
        id_list = list(range(0, len(path_list)))
        warnings.warn("Iteration list must have same dimension")
    if(not __is_equal_length(path_list, species_list)):
        species_list = __extend_list(species_list, path_list, key='unknown_species')
        warnings.warn("Iteration list must have same dimension")
    if(not __is_equal_length(path_list, sample_list)):
        sample_list = __extend_list(species_list, path_list, key='unknown_sample')
        warnings.warn("Iteration list must have same dimension")
    if(not __is_equal_length(path_list, name_list)):
        name_list = [os.path.splitext(os.path.basename(f))[0] for f in path_list]
        warnings.warn("Iteration list must have same dimension")
    return id_list, species_list, sample_list, name_list


def __extend_list(l1, l2, key='null'):
    l1.extend([key]*(len(l2)-len(l1)))
    return l1[0:len(l2)]


def __is_equal_length(*args):
    try:
        if(args):
            length = len(args[0])
            for v in args[1:]:
                if(len(v) == length):
                    continue
                else:
                    return False
            return True
        return True
    except Exception as e:
        print(e.args)
