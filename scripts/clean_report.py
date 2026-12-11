import pandas as pd

def cleanup(input_file):
    """Takes in input a csv file containing the data retrieved from the PDB search,
    The structure of the file should be: PDB ID, Chain Sequence, Chain Length, Chain Author ID;
    The function removes sequences that do not contain a Kunitz Domain (Length <40 or >80), keeps only one sequence for each ID,
    and returns a pandas dataframe with the filtered information"""
    with open(input_file, 'r') as ipf:
        df = pd.read_csv(ipf, header=0, skiprows =1, names = ['PDB ID', 'Sequence', 'Length', 'Chain ID',''])
        df = df.ffill()
        df = df.drop(columns=[''])

    clean_df = pd.DataFrame(columns=df.columns)
    for i, row in df.iterrows():
        if row['Length'] > 40 and row['Length']<80:
            clean_df.loc[len(clean_df)] = row
    clean_df = clean_df.drop_duplicates(subset=['PDB ID'])
    clean_df['PDB ID'] = clean_df['PDB ID'] + "_" + clean_df['Chain ID']
    clean_df['Length'] = clean_df['Length'].astype(int)
    clean_df = clean_df[['PDB ID', 'Sequence', 'Length']]
    return clean_df

if __name__ == '__main__':
    new_df = cleanup('rcsb_pdb_custom_report_20261112181029.csv')
    new_df.to_csv('data/clean_dataset', index=False, header=True)

