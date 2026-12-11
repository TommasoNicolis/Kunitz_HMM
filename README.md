# Kunitz_HMM
Project of Laboratory of Bioinformatics 1, creation of a profle HMM for identification of Kunitz domain

### Data Collection:
The data was collected from the Protein Data Bank database using the followinf filters in the advanced search:
* Identifier: Pfam Protein Family  --> PF000014
* Polymer Entitty Sequence Length > 40 AND Polymer Entity Sequence Length < 80
*  Data Collection Resolution <= 3.5 Å

A total of 135 PDB structures were retrieved; Using the Custom Report settings I download a file in .csv format containg the PDB ID, the sequence, the chain identifiers, and the chain length. (store in the cleaner_dataset file)
### Data Cleanup
Since the report included both homomers and heteromers, clean-up of the csv file was necessary:  
``` awk -F "," '{if ($1 != "") print $1,$4,$2,$3}' rcsb_pdb_custom_report_20261110180044.csv > clean_dataset ``` --> to remove the empty lines   
``` awk 'BEGIN {OFS=","} $4>40 && $4<80 {print $1,$2,$3}' clean_dataset > cleaner_dataset ``` --> to remove chains that have >80 or <40 residues (Not Kunitz domains)

I ended up with 107 sequences each one representing a single chain of the original PDB IDs

### Removing Redunduncy
The dataset contains homolog sequences derived from mutations, we need to generatw clusters of homologs to remove the redunduncy and avoid bias in the next steps.  
We used `MMSeq2` to generate such clusters. The following parameters were used:
* Sequence Identity: 0.95
* Coverage: 0.85  
` mmseqs easy-cluster pdb_seqs.fasta seqs_seed tmp --min-seq-id 0.95 --cov-mode 0 -c 0.85 --cluster-mode 1 `  

The clustering produced a total of 14 clusters. (Representive sequences in the seqs_seed_rep_seq.fasta file)
