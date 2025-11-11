"""
Aplicación de escritorio para visualizar flashcards
"""
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import csv
from pathlib import Path
import random


class FlashcardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 Flashcard Viewer")
        self.root.geometry("900x700")
        self.root.configure(bg="#667eea")
        
        self.flashcards = []
        self.current_index = 0
        self.showing_answer = False
        
        self.setup_ui()
        
    def setup_ui(self):
        # Frame principal
        main_frame = tk.Frame(self.root, bg="#667eea")
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Título
        title = tk.Label(
            main_frame,
            text="📚 Flashcard Viewer",
            font=("Arial", 32, "bold"),
            bg="#667eea",
            fg="white"
        )
        title.pack(pady=(0, 20))
        
        # Botón cargar archivo
        self.load_btn = tk.Button(
            main_frame,
            text="📁 Cargar archivo CSV",
            font=("Arial", 14),
            bg="white",
            fg="#667eea",
            padx=30,
            pady=15,
            command=self.load_csv,
            cursor="hand2",
            relief="flat",
            borderwidth=0
        )
        self.load_btn.pack(pady=10)
        
        # Frame de estadísticas
        self.stats_frame = tk.Frame(main_frame, bg="white", relief="flat")
        self.stats_frame.pack(fill="x", pady=10)
        self.stats_frame.pack_forget()  # Ocultar inicialmente
        
        self.stats_label = tk.Label(
            self.stats_frame,
            text="Carta 0 de 0",
            font=("Arial", 12),
            bg="white",
            fg="#333",
            pady=10
        )
        self.stats_label.pack()
        
        # Barra de progreso
        self.progress = ttk.Progressbar(
            main_frame,
            mode='determinate',
            length=300
        )
        self.progress.pack(pady=10)
        self.progress.pack_forget()
        
        # Frame de la tarjeta
        self.card_frame = tk.Frame(
            main_frame,
            bg="white",
            relief="raised",
            borderwidth=2
        )
        self.card_frame.pack(expand=True, fill="both", pady=20)
        self.card_frame.pack_forget()
        
        # Label de tipo (Pregunta/Respuesta)
        self.type_label = tk.Label(
            self.card_frame,
            text="PREGUNTA",
            font=("Arial", 10, "bold"),
            bg="white",
            fg="#999",
            anchor="w"
        )
        self.type_label.pack(anchor="nw", padx=20, pady=10)
        
        # Contenido de la tarjeta
        self.card_text = tk.Label(
            self.card_frame,
            text="",
            font=("Arial", 18),
            bg="white",
            fg="#333",
            wraplength=800,
            justify="center"
        )
        self.card_text.pack(expand=True, pady=50)
        
        # Source info
        self.source_label = tk.Label(
            self.card_frame,
            text="",
            font=("Arial", 9),
            bg="white",
            fg="#999",
            anchor="e"
        )
        self.source_label.pack(anchor="se", padx=20, pady=10)
        
        # Click para voltear
        self.card_frame.bind("<Button-1>", lambda e: self.flip_card())
        self.card_text.bind("<Button-1>", lambda e: self.flip_card())
        
        # Frame de controles
        self.controls_frame = tk.Frame(main_frame, bg="#667eea")
        self.controls_frame.pack(pady=10)
        self.controls_frame.pack_forget()
        
        # Botones de navegación
        btn_style = {
            "font": ("Arial", 12),
            "bg": "white",
            "fg": "#667eea",
            "padx": 20,
            "pady": 10,
            "cursor": "hand2",
            "relief": "flat",
            "borderwidth": 0
        }
        
        self.prev_btn = tk.Button(
            self.controls_frame,
            text="⬅️ Anterior",
            command=self.previous_card,
            **btn_style
        )
        self.prev_btn.grid(row=0, column=0, padx=5)
        
        self.flip_btn = tk.Button(
            self.controls_frame,
            text="🔄 Voltear",
            command=self.flip_card,
            **btn_style
        )
        self.flip_btn.grid(row=0, column=1, padx=5)
        
        self.next_btn = tk.Button(
            self.controls_frame,
            text="Siguiente ➡️",
            command=self.next_card,
            **btn_style
        )
        self.next_btn.grid(row=0, column=2, padx=5)
        
        # Segunda fila de controles
        self.shuffle_btn = tk.Button(
            self.controls_frame,
            text="🔀 Mezclar",
            command=self.shuffle_cards,
            font=("Arial", 12),
            bg="#FF9800",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            relief="flat",
            borderwidth=0
        )
        self.shuffle_btn.grid(row=1, column=0, padx=5, pady=10)
        
        self.reset_btn = tk.Button(
            self.controls_frame,
            text="🔁 Reiniciar",
            command=self.reset_progress,
            **btn_style
        )
        self.reset_btn.grid(row=1, column=1, padx=5, pady=10)
        
        # Hints de teclado
        hint_label = tk.Label(
            main_frame,
            text="💡 Usa ← → para navegar y ESPACIO para voltear",
            font=("Arial", 10),
            bg="#667eea",
            fg="#E0E0E0"
        )
        hint_label.pack(pady=10)
        hint_label.pack_forget()
        self.hint_label = hint_label
        
        # Atajos de teclado
        self.root.bind("<Left>", lambda e: self.previous_card())
        self.root.bind("<Right>", lambda e: self.next_card())
        self.root.bind("<space>", lambda e: self.flip_card())
        
    def load_csv(self):
        file_path = filedialog.askopenfilename(
            title="Seleccionar archivo CSV",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if not file_path:
            return
            
        try:
            self.flashcards = []
            with open(file_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    if 'question' in row and 'answer' in row:
                        self.flashcards.append({
                            'question': row['question'],
                            'answer': row['answer'],
                            'source': row.get('source', ''),
                            'created_at': row.get('created_at', '')
                        })
            
            if len(self.flashcards) == 0:
                messagebox.showerror("Error", "No se encontraron flashcards en el archivo")
                return
                
            # Mostrar interfaz de flashcards
            self.load_btn.pack_forget()
            self.stats_frame.pack(fill="x", pady=10)
            self.progress.pack(pady=10)
            self.card_frame.pack(expand=True, fill="both", pady=20)
            self.controls_frame.pack(pady=10)
            self.hint_label.pack(pady=10)
            
            self.current_index = 0
            self.show_card()
            
            messagebox.showinfo(
                "Éxito",
                f"Se cargaron {len(self.flashcards)} flashcards correctamente"
            )
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar el archivo: {str(e)}")
    
    def show_card(self):
        if not self.flashcards:
            return
            
        card = self.flashcards[self.current_index]
        self.showing_answer = False
        
        # Actualizar contenido
        self.type_label.config(text="QUESTION", fg="#667eea")
        self.card_text.config(text=card['question'])
        self.source_label.config(text=card['source'])
        self.card_frame.config(bg="white")
        self.type_label.config(bg="white")
        self.card_text.config(bg="white", fg="#333")
        self.source_label.config(bg="white")
        
        # Actualizar stats
        self.stats_label.config(
            text=f"Card {self.current_index + 1} of {len(self.flashcards)}"
        )
        
        # Actualizar progreso
        progress_value = ((self.current_index + 1) / len(self.flashcards)) * 100
        self.progress['value'] = progress_value
        
    def flip_card(self):
        if not self.flashcards:
            return
            
        card = self.flashcards[self.current_index]
        self.showing_answer = not self.showing_answer
        
        if self.showing_answer:
            self.type_label.config(text="ANSWER", fg="white")
            self.card_text.config(text=card['answer'], fg="white")
            self.card_frame.config(bg="#4CAF50")
            self.type_label.config(bg="#4CAF50")
            self.card_text.config(bg="#4CAF50")
            self.source_label.config(bg="#4CAF50", fg="white")
        else:
            self.show_card()
    
    def next_card(self):
        if not self.flashcards:
            return
            
        if self.current_index < len(self.flashcards) - 1:
            self.current_index += 1
            self.show_card()
    
    def previous_card(self):
        if not self.flashcards:
            return
            
        if self.current_index > 0:
            self.current_index -= 1
            self.show_card()
    
    def shuffle_cards(self):
        if not self.flashcards:
            return
            
        random.shuffle(self.flashcards)
        self.current_index = 0
        self.show_card()
        messagebox.showinfo("Mezclado", "Las tarjetas han sido mezcladas")
    
    def reset_progress(self):
        if not self.flashcards:
            return
            
        self.current_index = 0
        self.show_card()


def main():
    root = tk.Tk()
    app = FlashcardApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
