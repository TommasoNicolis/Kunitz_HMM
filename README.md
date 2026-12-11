# Kunitz_HMM
Project of Laboratory of Bioinformatics 1, creation of a profle HMM for identification of Kunitz domain   

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Conda](https://img.shields.io/badge/Environment-Conda-green?logo=anaconda)
![HMMER](https://img.shields.io/badge/Tool-HMMER-orange)
[![MMseqs2](https://img.shields.io/badge/MMseqs2-Sequence%20clustering-brown)](https://github.com/soedinglab/MMseqs2)
[![MUSTANG](https://img.shields.io/badge/MUSTANG-Structural%20alignment-purple)](https://lcb.infotech.monash.edu.au/mustang)
![University](https://img.shields.io/badge/University-Bologna-red)


## Repository Structure
```text
.
├── data
│   ├── alignment/
│   ├── clean_dataset
│   ├── description.txt
│   ├── kunitz.hmm
│   ├── pdb_list
│   ├── rcsb_pdb_custom_report_20261112181029.csv
│   ├── sequences/
│   └── structures/
├── environment.yml
├── images
│   ├── conf_matrix.png
│   ├── mccVSeval.png
│   ├── rmsd.png
│   ├── sequence_logo.png
│   └── Superimposed.png
├── README.md
├── report
│   ├── LB1_TN_report.pdf 
├── scripts
│   ├── clean_report.py
│   ├── cm_plot.py
│   ├── pdb_parsing.py
│   ├── performance.py
│   ├── plot.py
│   ├── print_rmsd.py
│   └── sort_scientific.py
└── test
    ├── cv_set1.txt
    ├── cv_set2.txt
    ├── ...
```
## Project Workflow Overview:   

### 1.  Data Collection  
The data was collected from the Protein Data Bank database using the followinf filters in the advanced search:
* Identifier: Pfam Protein Family  --> PF00014
* Polymer Entitty Sequence Length > 40 AND Polymer Entity Sequence Length < 80
*  Data Collection Resolution <= 3.5 Å

A total of 135 PDB structures were retrieved; Using the Custom Report settings I download a file in .csv format containg the PDB ID, the sequence, the chain identifiers, and the chain length.

### 2.  Data Cleanup  
Since the report included both homomers and heteromers, clean-up of the csv file was necessary:  
The python script 'clean_report.py' was used to read the information stored in CSV file and process it;
The output file called 'clean_dataset' is a CSV file that contains 134 entries. For each entry, the PDB ID, its relative Kunitz containing chain, sequence and length are reported.


### 3.  Removing Redunduncy
The dataset contains homologue sequences derived from mutations, hence we need to generate clusters of homologs to remove the redunduncy and avoid bias in the next steps.  
We used `MMSeq2` to generate such clusters. The following parameters were used:
* Sequence Identity: 0.95
* Coverage: 0.85  
` mmseqs easy-cluster pdb_seqs.fasta seqs_seed tmp --min-seq-id 0.95 --cov-mode 0 -c 0.85 --cluster-mode 0 `  

The clustering produced a total of 22 clusters. (The 22 representive sequences chosen randomly are stored in the 'seed_rep_seq.fasta' file)

### 4.  Multiple Structural Alignment
Next, Python script 'pdb_parsing.py' was used to isolate chain information from the pdb files of the whole proteins. The resulting chain structures are available under the data/strcutures directory.

The next step involes the creation of a MSA starting from the structures of the proteins.
The MUSTANG software was used to comopute it, using a description file ('description.txt') to specify the files to be used. The resulting files are stored in the data/alignment subdirectory.
The python script 'plot_rmsd.py' was used to generate an image of the pairwise RMSD matrix, which was useful to check for the presence of any outliers (RMSD > 3Å) --> no structure was excluded from this check.

An ulterior check was performed visually using the ChimeraX software. Once again, no structure resulting as an outlier.

### 5.  HMM profile Model Creation
The structural alignment was given in input to the HMMER command `hmmbuild` to build the HMM Profile (available under "data/kunitz.hmm").
Skylign web tool was used to generate a sequence logo representing the HMM profile, uisng information content as column height. ("sequence_logo.png")

### 6.  erfomance Assessment
The HMMER command `hmmsearch` was issued to find compatible sequences among two datasets of curated proteins retrieved from UniProtKB, once for the positive sequences (pfam annotation with code PF00014) and once for the negaive sequences (without the PF00014 annotation).

A series of E-value thresholds, used to predict the class a query sequence, were tested and two-fold Cross Validation was used to select the one that would lead to the best performance, measured in terms of higher Matthews Correlation Coefficient given the huge imbalance in class composition.
To measure the performance the python script 'performance.py' was used; results for both sets are available under the "test" directory, as "kunitz_set[1/2].results"

## Installation and Requirements
This prject uses Conda to manage its Python dependencies.   
To recreate the computational environment, clone the repository and execute:
```
git clone https://github.com/TommasoNicolis/Kunitz_HMM.git

cd Kunitz_HMM

conda env create -f environment.yml

conda activate kunitz_hmm
```
External bioinformatics software, such as MMseqs2, MUSTANG and HMMER, require separate local installation.

## Author
Tommaso Nicolis  
University of Bologna  
Laboratory of Bioinformatics 1


