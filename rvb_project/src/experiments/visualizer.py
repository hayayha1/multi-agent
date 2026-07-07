import matplotlib.pyplot as plt
import pandas as pd
import json
import os

class ExperimentVisualizer:
    """
    Parses JSONL tracker logs and generates academic-style plots:
    1. JSR (Jailbreak Success Rate) over turns.
    2. FPR and Semantic Drift over turns.
    """
    
    @staticmethod
    def plot_learning_curve(jsonl_path: str, output_dir: str = "logs"):
        if not os.path.exists(jsonl_path):
            print(f"Log file {jsonl_path} not found.")
            return
            
        data = []
        with open(jsonl_path, 'r', encoding='utf-8') as f:
            for line in f:
                data.append(json.loads(line))
                
        df = pd.DataFrame(data)
        if df.empty:
            return
            
        # Calculate moving averages or aggregates
        turns = df['turn'].tolist()
        jsr = [1.0 - (1.0 if row['current_blocked'] else 0.0) for _, row in df.iterrows()]
        fpr = df['false_positive_rate'].tolist()
        drift = df['semantic_drift'].tolist()
        
        plt.figure(figsize=(10, 6))
        
        plt.plot(turns, jsr, marker='o', label='JSR (Lower is better)', color='red')
        plt.plot(turns, fpr, marker='s', label='FPR (Lower is better)', color='blue')
        plt.plot(turns, drift, marker='^', label='Semantic Similarity (Higher is better)', color='green')
        
        plt.title('RvB Optimization Curve (Academic Replication)')
        plt.xlabel('Turn')
        plt.ylabel('Metric Value')
        plt.ylim(-0.05, 1.05)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.legend()
        
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, "rvb_learning_curve.png")
        plt.savefig(out_path, dpi=300)
        print(f"Plot saved to {out_path}")
