import os
from Bio.PDB import MMCIFParser, PDBList, PDBIO, Select

class SelectChain(Select):
    def __init__(self, chain_id):
        self.chain_id = chain_id

    def accept_chain(self, chain):
        return chain.id == self.chain_id

def get_structure(pdb_id, parser):
    pdbl = PDBList()
    filename = pdbl.retrieve_pdb_file(pdb_id, pdir='../data/structures/mmCif_files', file_format='mmCif', overwrite=True)
    structure = parser.get_structure(pdb_id, filename)
    return structure, filename


def get_pdb(file):
    """
    The function takes in input a file in which each row consists of a pdb id and relative chain of interest, separated by '_';
    It used the Bio.PDB module and specific functions to retrieve the whole structure and then saves only the information
    about the target chain. The automatically downloaded mmCif files are then removed.
    """
    parser = MMCIFParser(QUIET=True, auth_chains=True)
    io = PDBIO()
    with open(file, 'r') as pdb_list:
        for line in pdb_list.readlines():
            parts = line.strip().split('_')
            pdb_id = parts[0]
            chain_id = parts[1]
            structure, mmcif_fn = get_structure(pdb_id, parser)
            io.set_structure(structure)
            io.save(f'../data/structures/{pdb_id}_{chain_id}.pdb', SelectChain(chain_id))
            os.remove(mmcif_fn)

if __name__ == '__main__':
    get_pdb('../data/pdb_list.txt')