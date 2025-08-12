import re
import tkinter as tk
from tkinter import ttk, messagebox

class PasswordStrengthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Password Strength Checker")
        self.root.geometry("500x400")
        self.root.resizable(False, False)
        
        # Configure styles
        self.style = ttk.Style()
        self.style.configure('TLabel', font=('Arial', 10))
        self.style.configure('TButton', font=('Arial', 10))
        self.style.configure('TEntry', font=('Arial', 10))
        
        # Create widgets
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(
            main_frame, 
            text="Password Strength Checker", 
            font=('Arial', 14, 'bold')
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Password entry
        ttk.Label(main_frame, text="Enter Password:").grid(
            row=1, column=0, sticky=tk.W, pady=(0, 5))
        
        self.password_entry = ttk.Entry(
            main_frame, 
            width=30, 
            show="•"
        )
        self.password_entry.grid(row=1, column=1, sticky=tk.EW, pady=(0, 5))
        self.password_entry.bind("<KeyRelease>", self.on_password_change)
        
        # Show password checkbox
        self.show_password_var = tk.BooleanVar()
        show_password_cb = ttk.Checkbutton(
            main_frame,
            text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password_visibility
        )
        show_password_cb.grid(row=2, column=1, sticky=tk.W, pady=(0, 10))
        
        # Strength meter
        ttk.Label(main_frame, text="Strength:").grid(
            row=3, column=0, sticky=tk.W)
        
        self.strength_meter = ttk.Progressbar(
            main_frame,
            orient=tk.HORIZONTAL,
            length=200,
            mode='determinate'
        )
        self.strength_meter.grid(row=3, column=1, sticky=tk.W)
        
        self.strength_label = ttk.Label(main_frame, text="", font=('Arial', 10, 'bold'))
        self.strength_label.grid(row=4, column=1, sticky=tk.W)
        
        # Feedback text
        ttk.Label(main_frame, text="Feedback:").grid(
            row=5, column=0, sticky=tk.NW, pady=(10, 0))
        
        self.feedback_text = tk.Text(
            main_frame,
            width=40,
            height=8,
            wrap=tk.WORD,
            state=tk.DISABLED,
            font=('Arial', 9)
        )
        self.feedback_text.grid(row=5, column=1, sticky=tk.EW, pady=(10, 0))
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        
    def toggle_password_visibility(self):
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="•")
    
    def on_password_change(self, event=None):
        password = self.password_entry.get()
        results = self.assess_password_strength(password)
        self.update_display(results)
    
    def assess_password_strength(self, password):
        """Assess the strength of a password and provide feedback."""
        
        # Initialize variables
        length = len(password)
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = bool(re.search(r'[!@#$%^&*(),.?":{}|<>]', password))
        common_passwords = ['password', '123456', 'qwerty', 'letmein', 'welcome']
        
        # Calculate score
        score = 0
        
        # Length check
        if length >= 12:
            score += 3
        elif length >= 8:
            score += 2
        elif length >= 6:
            score += 1
        
        # Character diversity
        if has_upper:
            score += 1
        if has_lower:
            score += 1
        if has_digit:
            score += 1
        if has_special:
            score += 2
        
        # Deductions for common patterns
        if password.lower() in common_passwords:
            score = 0  # Immediately fail if it's a common password
        
        if re.search(r'(.)\1{2,}', password):  # Repeated characters like 'aaa'
            score -= 1
        
        if re.search(r'123|abc|qwerty', password.lower()):  # Common sequences
            score -= 1
        
        # Cap score at 10
        score = max(0, min(score, 10))
        
        # Determine strength level and color
        if score <= 2:
            strength = "Very Weak"
            color = "red"
        elif score <= 4:
            strength = "Weak"
            color = "orange"
        elif score <= 6:
            strength = "Moderate"
            color = "yellow"
        elif score <= 8:
            strength = "Strong"
            color = "light green"
        else:
            strength = "Very Strong"
            color = "green"
        
        # Prepare feedback
        feedback = []
        
        if length == 0:
            feedback.append("Please enter a password to assess.")
        else:
            if length < 8:
                feedback.append("⚠️ Password is too short (minimum 8 characters recommended).")
            else:
                feedback.append(f"✓ Length: {length} characters (good).")
            
            if not has_upper:
                feedback.append("⚠️ Add uppercase letters to strengthen your password.")
            if not has_lower:
                feedback.append("⚠️ Add lowercase letters to strengthen your password.")
            if not has_digit:
                feedback.append("⚠️ Add numbers to strengthen your password.")
            if not has_special:
                feedback.append("⚠️ Add special characters (!@#$ etc.) to strengthen your password.")
            
            if password.lower() in common_passwords:
                feedback = ["❌ This password is too common and easily guessable."]
        
        # Return results
        return {
            "password": password,
            "length": length,
            "has_upper": has_upper,
            "has_lower": has_lower,
            "has_digit": has_digit,
            "has_special": has_special,
            "strength": strength,
            "color": color,
            "score": score,
            "feedback": feedback
        }
    
    def update_display(self, results):
        """Update the GUI with assessment results."""
        # Update strength meter and label
        self.strength_meter['value'] = results['score'] * 10
        self.strength_meter['style'] = 'red.Horizontal.TProgressbar' if results['score'] <= 4 else \
                                      'orange.Horizontal.TProgressbar' if results['score'] <= 6 else \
                                      'yellow.Horizontal.TProgressbar' if results['score'] <= 8 else \
                                      'green.Horizontal.TProgressbar'
        
        self.strength_label.config(
            text=f"{results['strength']} ({results['score']}/10)",
            foreground=results['color']
        )
        
        # Update feedback text
        self.feedback_text.config(state=tk.NORMAL)
        self.feedback_text.delete(1.0, tk.END)
        
        if results['feedback']:
            for item in results['feedback']:
                self.feedback_text.insert(tk.END, f"• {item}\n")
        
        self.feedback_text.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    
    # Configure custom styles for the progress bar
    style = ttk.Style()
    style.theme_use('clam')
    style.configure('red.Horizontal.TProgressbar', background='red')
    style.configure('orange.Horizontal.TProgressbar', background='orange')
    style.configure('yellow.Horizontal.TProgressbar', background='yellow')
    style.configure('green.Horizontal.TProgressbar', background='green')
    
    app = PasswordStrengthApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()