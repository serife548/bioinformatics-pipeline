import pandas as pd
from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
import sys

def analyze(input_file, output_file):
    try:
        data = []
        for record in SeqIO.parse(input_file, "fastq"):
            gc = gc_fraction(record.seq) * 100
            length = len(record.seq)
            qual = record.letter_annotations["phred_quality"]
            avg_qual = sum(qual) / length if length > 0 else 0
            data.append([gc, length, avg_qual])
        
        df = pd.DataFrame(data, columns=['GC', 'Length', 'Quality'])
        df.to_csv(output_file, index=False)
        print("--- BAŞARILI: Analiz bitti ve dosya kaydedildi! ---")
    except Exception as e:
        print(f"--- HATA OLUŞTU: {e} ---")

if __name__ == "__main__":
    analyze(sys.argv[1], sys.argv[2])
