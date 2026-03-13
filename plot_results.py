import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sys

def plot(input_csv):
    df = pd.read_csv(input_csv)
    plt.figure(figsize=(10, 6))
    
    # GC İçeriği Dağılımı Grafiği
    sns.histplot(df['GC'], kde=True, color='blue')
    plt.title('DNA GC İçeriği Dağılımı')
    plt.xlabel('GC Yüzdesi (%)')
    plt.ylabel('Frekans')
    
    output_png = "results/grafik_gc.png"
    plt.savefig(output_png)
    print(f"--- GRAFİK OLUŞTURULDU: {output_png} ---")

if __name__ == "__main__":
    plot(sys.argv[1])
