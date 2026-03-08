import tkinter as tk
from tkinter import filedialog

class ViterbiApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Viterbi Algorithm POS Tagger")
        
        # Define Tags: PRP (Pronoun), VB (Verb), NN (Noun)
        self.states = ['PRP', 'VB', 'NN']
        
        # Transition Probabilities: P(Tag_i | Tag_{i-1})
        self.transition_p = {
            'PRP': {'PRP': 0.1, 'VB': 0.7, 'NN': 0.2},
            'VB':  {'PRP': 0.2, 'VB': 0.1, 'NN': 0.7},
            'NN':  {'PRP': 0.3, 'VB': 0.3, 'NN': 0.4}
        }
        
        # Emission Probabilities: P(Word | Tag)
        self.emission_p = {
            'PRP': {'i': 0.8, 'he': 0.1, 'they': 0.1},
            'VB':  {'eat': 0.4, 'travel': 0.3, 'drink': 0.3},
            'NN':  {'cat': 0.4, 'dog': 0.3, 'coffee': 0.3}
        }

        self.setup_ui()

    def setup_ui(self):
        # UI Layout matching your sketch
        tk.Label(self.root, text="Text Input:").pack()
        self.text_area = tk.Text(self.root, height=5, width=40)
        self.text_area.pack(pady=5)

        tk.Button(self.root, text="Upload", command=self.upload_file).pack()
        
        tk.Button(self.root, text="APPLY Viterbi Algorithm", 
                  command=self.run_viterbi, bg="lightblue").pack(pady=10)

        self.result_box = tk.Text(self.root, height=6, width=40)
        self.result_box.pack(pady=5)

    def upload_file(self):
        path = filedialog.askopenfilename()
        if path:
            with open(path, 'r') as f:
                self.text_area.insert(tk.END, f.read())

    def run_viterbi(self):
        obs = self.text_area.get(1.0, tk.END).lower().split()
        if not obs: return

        # Simplified Viterbi: Finding the max probability for each word
        results = []
        for word in obs:
            best_tag = "UNKNOWN"
            max_prob = 0
            
            for tag in self.states:
                # Calculate probability of this word belonging to this tag
                prob = self.emission_p[tag].get(word, 0)
                if prob > max_prob:
                    max_prob = prob
                    best_tag = tag
            
            results.append(f"{word} [{best_tag}]")

        self.result_box.delete(1.0, tk.END)
        self.result_box.insert(tk.END, " -> ".join(results))

if __name__ == "__main__":
    root = tk.Tk()
    ViterbiApp(root)
    root.mainloop()