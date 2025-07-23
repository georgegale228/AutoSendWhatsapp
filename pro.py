import pywhatkit
import schedule
import time
from datetime import datetime
import customtkinter as ctk
from threading import Thread
from PIL import Image
import os
import sys
import pyautogui
import webbrowser


class WhatsAppSchedulerApp:
    def __init__(self):
        # Configuration de l'apparence
        ctk.set_appearance_mode("Dark")
        ctk.set_default_color_theme("green")  # Thème vert pour correspondre à WhatsApp

        # Création de la fenêtre principale
        self.root = ctk.CTk()
        self.root.title("WhatsApp Scheduler Pro")
        self.root.geometry("700x750")
        self.root.minsize(600, 700)

        # Icône de l'application
        try:
            self.root.iconbitmap(self.resource_path("whatsapp_icon.ico"))
        except:
            pass

        # Variables
        self.phone_number = ctk.StringVar(value="+22893036351")
        self.message_text = ctk.StringVar(value="Bonjour ! 😊 Passez une excellente journée !")
        self.schedule_time = ctk.StringVar(value="12:23")
        self.status_text = ctk.StringVar(value="Prêt à envoyer des messages")
        self.dark_mode = ctk.BooleanVar(value=True)

        # Style personnalisé
        self.title_font = ctk.CTkFont(family="Segoe UI", size=24, weight="bold")
        self.label_font = ctk.CTkFont(family="Segoe UI", size=14)
        self.button_font = ctk.CTkFont(family="Segoe UI", size=14, weight="bold")
        self.status_font = ctk.CTkFont(family="Segoe UI", size=13, slant="italic")

        # Couleurs personnalisées
        self.whatsapp_green = "#25D366"
        self.whatsapp_dark_green = "#128C7E"
        self.whatsapp_blue = "#34B7F1"

        # Création des widgets
        self.create_widgets()

        # Démarrer le thread de planification
        self.running = True
        self.schedule_thread = Thread(target=self.run_schedule_loop, daemon=True)
        self.schedule_thread.start()

    def resource_path(self, relative_path):
        """ Get absolute path to resource """
        try:
            base_path = sys._MEIPASS
        except Exception:
            base_path = os.path.abspath(".")
        return os.path.join(base_path, relative_path)

    def create_widgets(self):
        # Frame principale avec dégradé de couleur
        main_frame = ctk.CTkFrame(self.root, corner_radius=20, border_width=2, border_color="#075E54")
        main_frame.pack(pady=25, padx=25, fill="both", expand=True)

        # Header avec logo
        header_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        header_frame.pack(pady=(20, 10), padx=20, fill="x")

        # Logo et titre
        logo_frame = ctk.CTkFrame(header_frame, fg_color="transparent")
        logo_frame.pack(side="left", padx=10)

        try:
            whatsapp_logo = ctk.CTkImage(Image.open(self.resource_path("whatsapp_logo.png")), size=(40, 40))
            logo_label = ctk.CTkLabel(logo_frame, image=whatsapp_logo, text="")
            logo_label.pack(side="left")
        except:
            pass

        title_label = ctk.CTkLabel(logo_frame,
                                   text="WhatsApp Scheduler Pro",
                                   font=self.title_font)
        title_label.pack(side="left", padx=10)

        mode_switch = ctk.CTkSwitch(header_frame, text="Mode Clair",
                                    variable=self.dark_mode,
                                    command=self.toggle_appearance_mode,
                                    font=self.label_font,
                                    button_color="#075E54",
                                    progress_color=self.whatsapp_green)
        mode_switch.pack(side="right", padx=10)

        # Section de configuration
        config_frame = ctk.CTkFrame(main_frame, corner_radius=15, fg_color="#1F1F1F")
        config_frame.pack(pady=15, padx=20, fill="both", expand=True)

        # Champ numéro de téléphone
        phone_frame = ctk.CTkFrame(config_frame, fg_color="transparent")
        phone_frame.pack(fill="x", padx=15, pady=(15, 5))
        ctk.CTkLabel(phone_frame,
                     text="Numéro de téléphone:",
                     font=self.label_font).pack(side="left", padx=(0, 10))
        phone_entry = ctk.CTkEntry(phone_frame,
                                   textvariable=self.phone_number,
                                   height=40,
                                   font=self.label_font,
                                   corner_radius=10,
                                   border_color="#075E54")
        phone_entry.pack(side="right", expand=True, fill="x")

        # Champ message
        message_frame = ctk.CTkFrame(config_frame, fg_color="transparent")
        message_frame.pack(fill="x", padx=15, pady=10)
        ctk.CTkLabel(message_frame,
                     text="Message:",
                     font=self.label_font).pack(side="left", padx=(0, 10), anchor="n")
        message_entry = ctk.CTkTextbox(message_frame,
                                       height=150,
                                       font=self.label_font,
                                       corner_radius=10,
                                       border_color="#075E54",
                                       wrap="word")
        message_entry.insert("1.0", self.message_text.get())
        message_entry.bind("<FocusOut>", lambda e: self.message_text.set(message_entry.get("1.0", "end-1c")))
        message_entry.pack(side="right", expand=True, fill="both")

        # Champ heure de planification
        time_frame = ctk.CTkFrame(config_frame, fg_color="transparent")
        time_frame.pack(fill="x", padx=15, pady=(5, 15))
        ctk.CTkLabel(time_frame,
                     text="Heure d'envoi (HH:MM):",
                     font=self.label_font).pack(side="left", padx=(0, 10))
        time_entry = ctk.CTkEntry(time_frame,
                                  textvariable=self.schedule_time,
                                  height=40,
                                  font=self.label_font,
                                  corner_radius=10,
                                  border_color="#075E54")
        time_entry.pack(side="right", expand=True, fill="x")

        # Boutons d'action
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=15, padx=20, fill="x")

        send_now_btn = ctk.CTkButton(button_frame,
                                     text="Envoyer Maintenant",
                                     command=self.send_now,
                                     fg_color=self.whatsapp_green,
                                     hover_color=self.whatsapp_dark_green,
                                     font=self.button_font,
                                     height=45,
                                     corner_radius=10,
                                     border_color="#075E54",
                                     border_width=2)
        send_now_btn.pack(side="left", expand=True, padx=10)

        schedule_btn = ctk.CTkButton(button_frame,
                                     text="Planifier l'Envoi",
                                     command=self.schedule_message,
                                     fg_color=self.whatsapp_blue,
                                     hover_color=self.whatsapp_dark_green,
                                     font=self.button_font,
                                     height=45,
                                     corner_radius=10,
                                     border_color="#075E54",
                                     border_width=2)
        schedule_btn.pack(side="right", expand=True, padx=10)

        # Section de statut
        status_frame = ctk.CTkFrame(main_frame, corner_radius=15, fg_color="#1F1F1F")
        status_frame.pack(pady=(0, 20), padx=20, fill="both", expand=True)

        status_label = ctk.CTkLabel(status_frame,
                                    textvariable=self.status_text,
                                    font=self.status_font,
                                    wraplength=500,
                                    justify="left",
                                    padx=15,
                                    pady=15)
        status_label.pack(fill="both", expand=True)

        # Footer
        footer_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        footer_frame.pack(pady=(0, 15), padx=20, fill="x", side="bottom")

        ctk.CTkLabel(footer_frame,
                     text="© 2025 WhatsApp Scheduler Pro",
                     font=ctk.CTkFont(size=11, family="Segoe UI"),
                     text_color="gray70").pack(side="bottom")

    def toggle_appearance_mode(self):
        mode = "Light" if self.dark_mode.get() else "Dark"
        ctk.set_appearance_mode(mode)

        # Ajuster les couleurs des frames en mode clair
        if mode == "Light":
            for widget in self.root.winfo_children():
                if isinstance(widget, ctk.CTkFrame) and widget.cget("fg_color") == "#1F1F1F":
                    widget.configure(fg_color="#F0F0F0")
        else:
            for widget in self.root.winfo_children():
                if isinstance(widget, ctk.CTkFrame) and widget.cget("fg_color") == "#F0F0F0":
                    widget.configure(fg_color="#1F1F1F")

    def send_message(self):
        try:
            self.status_text.set("Ouverture de WhatsApp Web...")
            self.root.update()

            # Ouvrir WhatsApp Web avec le numéro pré-rempli
            webbrowser.open(f"https://web.whatsapp.com/send?phone={self.phone_number.get()[1:]}")

            # Attendre que la page se charge (ajustez selon votre connexion)
            time.sleep(20)

            # Vérifier si WhatsApp Web est prêt
            self.status_text.set("Envoi du message...")
            self.root.update()

            # Saisir le message
            pyautogui.write(self.message_text.get())
            time.sleep(1)

            # Envoyer le message
            pyautogui.press('enter')

            # Attendre la confirmation d'envoi
            time.sleep(15)  # <-- Attente plus longue ici pour s'assurer que le message est bien parti

            # Fermer l'onglet
            pyautogui.hotkey('ctrl', 'w')

            self.status_text.set(
                f"✓ Message envoyé avec succès à {self.phone_number.get()} à {datetime.now().strftime('%H:%M')}")

        except Exception as e:
            self.status_text.set(f"✗ Erreur lors de l'envoi: {str(e)}")

    def send_now(self):
        Thread(target=self.send_message, daemon=True).start()

    def schedule_message(self):
        schedule_time = self.schedule_time.get()
        try:
            datetime.strptime(schedule_time, "%H:%M")
            schedule.clear()
            schedule.every().day.at(schedule_time).do(self.send_message)
            self.status_text.set(
                f"✓ Message planifié chaque jour à {schedule_time}\nProchain envoi aujourd'hui à {schedule_time}")
        except ValueError:
            self.status_text.set("✗ Format d'heure invalide! Utilisez HH:MM (ex: 14:30)")

    def run_schedule_loop(self):
        while self.running:
            schedule.run_pending()
            time.sleep(1)

    def on_close(self):
        self.running = False
        self.root.destroy()

    def run(self):
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)
        self.root.mainloop()


if __name__ == "__main__":
    app = WhatsAppSchedulerApp()
    app.run()