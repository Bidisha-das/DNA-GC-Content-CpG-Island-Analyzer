DNA GC Content & CpG Island Analyzer 🧬

A Python-based bioinformatics application designed to analyze DNA sequences, calculate nucleotide composition, determine GC and AT content, and identify potential CpG island regions using a sliding-window approach.

🚀 Live Application

Try the DNA GC Content & CpG Island Analyzer here:

[Open DNA Analyzer](https://dna-gc-content-cpg-island-analyzer-vyp25tdaheaotwxgyahujj.streamlit.app/)

Features

- DNA sequence input and validation.
- Calculation of nucleotide counts (A, T, G, C).
- Calculation of individual nucleotide percentages.
- Calculation of overall AT and GC content.
- Sliding-window analysis for potential CpG island detection.
- Visualization of nucleotide composition using pie charts.
- Visualization of GC content and CpG counts.
- Customizable graph colours.
- Downloadable ZIP report containing analysis data, graphs, DNA sequence, and detected regions.

 📸 Application Screenshots

1. Main Interface

![Main Interface 1](screenshots/main%20interface%201.png)

![Main Interface 2](screenshots/main%20interface%202.png)

2. DNA Analysis Results

![Analysis Result 1](screenshots/analysis%20result%201.png)

![Analysis Result 2](screenshots/analysis%20result%202.png)

![Analysis Result 3](screenshots/analysis%20result%203.png)

![Analysis Result 4](screenshots/analysis%20result%204.png)

 3. Graph Color Customization

![Graph Color Customization](screenshots/graph%20color%20customization.png)

4. Report Download

![Download Report Feature](screenshots/download_%20report%20feature%20.png)

Technologies Used

- Python
- Streamlit
- Matplotlib
- Pandas

Project Structure

DNA-GC-Content-CpG-Analyzer/
│
├── app.py
├── dna_analysis.py
├── images/
│   ├── our little scientist.png
│   ├── laboratory decoration.png
│   └── molecular structure.png
│
└── README.md

Installation and Usage

1. Clone or download this repository.
2. Open the project folder.
3. Install the required libraries:

python -m pip install streamlit matplotlib pandas

4. Run the application:

streamlit run app.py

5. Open the local URL displayed in the terminal to use the application.

CpG Island Detection Approach

The application uses a sliding-window approach with the following settings:

- Window size: 200 bp
- Step size: 10 bp
- GC content threshold: Greater than 50%
- Observed/Expected CpG ratio threshold: Greater than 0.6

The detected regions are reported as potential CpG island candidates based on these selected criteria.

Output

The downloadable ZIP report includes:

- DNA analysis data in CSV format.
- Nucleotide composition graph.
- AT and GC composition graph.
- GC content and CpG analysis graph.
- Original DNA sequence in TXT format.
- Detected CpG island regions in TXT format.

Author

Bidisha Das
Third-Year B.Tech Biotechnology Student
Adamas University
Batch: 2024-2028
