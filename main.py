import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class ImageResizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("AI-Inspired Image Resizer")
        self.root.geometry("800x600")
        self.root.configure(bg="#1e1e2f")

        self.image_path = None
        self.original_image = None
        self.display_image = None

        self.setup_ui()

    def setup_ui(self):
        # Title
        title = tk.Label(self.root, text="🧠 Image Resizer", font=("Helvetica", 20), bg="#1e1e2f", fg="white")
        title.pack(pady=10)

        # Upload Button
        upload_btn = tk.Button(self.root, text="Upload Image", command=self.upload_image, bg="#3e3e5e", fg="white")
        upload_btn.pack(pady=5)

        # Canvas for Image Preview
        self.canvas = tk.Canvas(self.root, width=500, height=300, bg="#2e2e3f", bd=0, highlightthickness=0)
        self.canvas.pack(pady=10)

        # Resize Inputs
        input_frame = tk.Frame(self.root, bg="#1e1e2f")
        input_frame.pack(pady=5)

        tk.Label(input_frame, text="Width:", bg="#1e1e2f", fg="white").grid(row=0, column=0, padx=5)
        self.width_entry = tk.Entry(input_frame, width=10)
        self.width_entry.grid(row=0, column=1)

        tk.Label(input_frame, text="Height:", bg="#1e1e2f", fg="white").grid(row=0, column=2, padx=5)
        self.height_entry = tk.Entry(input_frame, width=10)
        self.height_entry.grid(row=0, column=3)

        resize_btn = tk.Button(input_frame, text="Resize & Save", command=self.resize_image, bg="#4e4e6e", fg="white")
        resize_btn.grid(row=0, column=4, padx=10)

    def upload_image(self):
        filetypes = [("Image files", "*.jpg *.jpeg *.png *.bmp *.gif")]
        self.image_path = filedialog.askopenfilename(title="Select Image", filetypes=filetypes)
        if self.image_path:
            self.original_image = Image.open(self.image_path)
            self.display_image = ImageTk.PhotoImage(self.original_image.resize((500, 300)))
            self.canvas.create_image(250, 150, image=self.display_image)

            # Autofill dimensions
            w, h = self.original_image.size
            self.width_entry.delete(0, tk.END)
            self.width_entry.insert(0, str(w))
            self.height_entry.delete(0, tk.END)
            self.height_entry.insert(0, str(h))

    def resize_image(self):
        if not self.original_image:
            messagebox.showerror("Error", "No image uploaded.")
            return

        try:
            new_width = int(self.width_entry.get())
            new_height = int(self.height_entry.get())
            resized = self.original_image.resize((new_width, new_height))
            save_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                     filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg")])
            if save_path:
                resized.save(save_path)
                messagebox.showinfo("Success", f"Image saved to {save_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Resize failed: {e}")

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageResizerApp(root)
    root.mainloop()
